'use strict';

const crypto = require('crypto');
const { onRequest } = require('firebase-functions/v2/https');
const admin = require('firebase-admin');

if (!admin.apps.length) {
  admin.initializeApp();
}

const db = () => admin.firestore();

// ---------------------------------------------------------------------------
// Security: CORS Allowlist, App Check, and Sliding-Window Rate Limiter
// ---------------------------------------------------------------------------

const STATIC_ALLOWED_ORIGINS = new Set([
  'http://localhost:8080',
  'http://127.0.0.1:8080',
  'https://localhost:8080',
  'https://127.0.0.1:8080',
]);

function isAllowedOrigin(origin) {
  if (!origin) return false;
  if (STATIC_ALLOWED_ORIGINS.has(origin)) return true;

  const extra = (process.env.ALLOWED_ORIGINS || '')
    .split(',')
    .map((s) => s.trim())
    .filter(Boolean);
  if (extra.includes(origin)) return true;

  try {
    const parsed = new URL(origin);
    if (parsed.protocol === 'https:') {
      if (parsed.hostname.endsWith('.web.app') || parsed.hostname.endsWith('.firebaseapp.com')) {
        return true;
      }
    }
  } catch (_) {
    return false;
  }
  return false;
}

function applyCors(req, res) {
  res.set('Cache-Control', 'no-store');
  res.set('Vary', 'Origin');

  const origin = req.headers.origin;
  if (origin) {
    if (!isAllowedOrigin(origin)) {
      res.status(403).json({ error: 'Origin not allowed.' });
      return false;
    }
    res.set('Access-Control-Allow-Origin', origin);
    res.set('Access-Control-Allow-Methods', 'GET, POST, OPTIONS');
    res.set('Access-Control-Allow-Headers', 'Content-Type, Authorization, X-Firebase-AppCheck, X-Admin-Key');
    res.set('Access-Control-Max-Age', '3600');
  }

  if (req.method === 'OPTIONS') {
    res.status(204).send('');
    return false;
  }
  return true;
}

async function verifyOptionalAppCheck(req) {
  const token = req.headers['x-firebase-appcheck'];
  const required = process.env.REQUIRE_APP_CHECK === 'true';

  if (!token) {
    return !required;
  }
  try {
    await admin.appCheck().verifyToken(String(token));
    return true;
  } catch (_) {
    return false;
  }
}

// In-memory sliding-window rate limiter keyed by IP or UID.
const rateBuckets = new Map();

function checkRateLimit(key, maxRequests = 60, windowMs = 60_000) {
  const now = Date.now();
  const cutoff = now - windowMs;
  let timestamps = rateBuckets.get(key);
  if (!timestamps) {
    timestamps = [];
    rateBuckets.set(key, timestamps);
  }
  while (timestamps.length > 0 && timestamps[0] <= cutoff) {
    timestamps.shift();
  }
  if (timestamps.length >= maxRequests) {
    return false;
  }
  timestamps.push(now);

  // Periodic cleanup to prevent unbounded memory growth.
  if (rateBuckets.size > 5000) {
    for (const [k, list] of rateBuckets.entries()) {
      if (list.length === 0 || list[list.length - 1] <= cutoff) {
        rateBuckets.delete(k);
      }
    }
  }
  return true;
}

function getClientIp(req) {
  const fwd = req.headers['x-forwarded-for'];
  if (typeof fwd === 'string' && fwd.length > 0) {
    return fwd.split(',')[0].trim();
  }
  return req.ip || 'unknown';
}

function deny(res, status, message) {
  return res.status(status).json({ error: message });
}

// ---------------------------------------------------------------------------
// Helpers: Token Hashing, PII Rejection, and Payload Validation
// ---------------------------------------------------------------------------

const TOKEN_RE = /^QL-[A-Za-z0-9_-]{4,64}$/;
const PII_KEYS = new Set([
  'email',
  'e-mail',
  'name',
  'fullname',
  'full_name',
  'firstname',
  'lastname',
  'phone',
  'phonenumber',
  'phone_number',
  'ip',
  'ipaddress',
  'ip_address',
  'address',
  'uid',
  'userid',
  'user_id',
  'deviceid',
  'device_id',
]);

function sha256Hex(value) {
  return crypto.createHash('sha256').update(String(value), 'utf8').digest('hex');
}

function containsPiiKey(obj, depth = 0) {
  if (depth > 8 || obj == null || typeof obj !== 'object') return false;
  if (Array.isArray(obj)) {
    return obj.some((item) => containsPiiKey(item, depth + 1));
  }
  for (const key of Object.keys(obj)) {
    if (PII_KEYS.has(key.toLowerCase())) return true;
    if (containsPiiKey(obj[key], depth + 1)) return true;
  }
  return false;
}

function constantTimeEqual(a, b) {
  if (typeof a !== 'string' || typeof b !== 'string') return false;
  const bufA = Buffer.from(a, 'utf8');
  const bufB = Buffer.from(b, 'utf8');
  if (bufA.length !== bufB.length) return false;
  return crypto.timingSafeEqual(bufA, bufB);
}

// ---------------------------------------------------------------------------
// 1. POST /validateToken
// ---------------------------------------------------------------------------

exports.validateToken = onRequest({ cors: false }, async (req, res) => {
  if (!applyCors(req, res)) return;
  if (req.method !== 'POST') return deny(res, 405, 'Method not allowed.');

  if (!(await verifyOptionalAppCheck(req))) {
    return deny(res, 401, 'Invalid App Check token.');
  }

  const ip = getClientIp(req);
  if (!checkRateLimit(`validate:${ip}`, 30, 60_000)) {
    return deny(res, 429, 'Too many requests.');
  }

  const token = req.body && typeof req.body.token === 'string' ? req.body.token.trim() : '';
  if (!TOKEN_RE.test(token)) {
    return deny(res, 400, 'Invalid token format.');
  }

  const hash = sha256Hex(token);
  const snap = await db().collection('studyTokens').doc(hash).get();
  if (!snap.exists) {
    return res.status(200).json({ valid: false });
  }

  const data = snap.data() || {};
  if (data.revoked === true) {
    return res.status(200).json({ valid: false });
  }

  // Never expose `variant` or the token list.
  return res.status(200).json({ valid: true });
});

// ---------------------------------------------------------------------------
// 2. POST /submitRun
// ---------------------------------------------------------------------------

const TIMELINE_CHUNK_SIZE = 200;

exports.submitRun = onRequest({ cors: false }, async (req, res) => {
  if (!applyCors(req, res)) return;
  if (req.method !== 'POST') return deny(res, 405, 'Method not allowed.');

  if (!(await verifyOptionalAppCheck(req))) {
    return deny(res, 401, 'Invalid App Check token.');
  }

  const ip = getClientIp(req);
  if (!checkRateLimit(`submit:${ip}`, 20, 60_000)) {
    return deny(res, 429, 'Too many requests.');
  }

  const body = req.body;
  if (!body || typeof body !== 'object' || Array.isArray(body)) {
    return deny(res, 400, 'Invalid JSON payload.');
  }

  if (containsPiiKey(body)) {
    return deny(res, 400, 'Payload must not contain PII fields.');
  }

  const {
    code,
    sim,
    variant,
    completed,
    total,
    satisfaction,
    secondTicks,
    clicks,
    telemetryExt,
    elementDwellMs,
  } = body;

  if (typeof code !== 'string' || !TOKEN_RE.test(code.trim())) {
    return deny(res, 400, 'Invalid or missing run code.');
  }
  if (typeof sim !== 'string' || sim.length === 0 || sim.length > 64) {
    return deny(res, 400, 'Invalid sim identifier.');
  }
  if (typeof variant !== 'string' || variant.length === 0 || variant.length > 32) {
    return deny(res, 400, 'Invalid variant.');
  }
  if (typeof completed !== 'number' || !Number.isFinite(completed) || completed < 0) {
    return deny(res, 400, 'Invalid completed count.');
  }
  if (typeof total !== 'number' || !Number.isFinite(total) || total < 0) {
    return deny(res, 400, 'Invalid total count.');
  }
  if (
    satisfaction !== undefined &&
    satisfaction !== null &&
    (typeof satisfaction !== 'number' || !Number.isFinite(satisfaction))
  ) {
    return deny(res, 400, 'Invalid satisfaction score.');
  }

  const ticksArr = Array.isArray(secondTicks) ? secondTicks : [];
  const clicksArr = Array.isArray(clicks) ? clicks : [];
  if (ticksArr.length > 10_000 || clicksArr.length > 10_000) {
    return deny(res, 400, 'Timeline payload exceeds maximum size.');
  }

  const dwellObj = (elementDwellMs !== null && typeof elementDwellMs === 'object' && !Array.isArray(elementDwellMs)) ? elementDwellMs : {};
  const dwellKeys = Object.keys(dwellObj);
  if (dwellKeys.length > 512) {
    return deny(res, 400, 'Element dwell payload exceeds maximum size.');
  }
  for (const k of dwellKeys) {
    const v = dwellObj[k];
    if (typeof v !== 'number' || !Number.isFinite(v) || v < 0) {
      return deny(res, 400, 'Invalid element dwell value.');
    }
  }

  const runId = crypto.randomUUID();
  const codeHash = sha256Hex(code.trim());
  const now = admin.firestore.FieldValue.serverTimestamp();

  const hasTelemetry =
    (telemetryExt !== null && typeof telemetryExt === 'object') || dwellKeys.length > 0;

  const runDoc = {
    id: runId,
    codeHash,
    sim,
    variant,
    completed,
    total,
    satisfaction: satisfaction ?? null,
    tickCount: ticksArr.length,
    clickCount: clicksArr.length,
    hasTelemetry,
    withdrawn: false,
    createdAt: now,
  };

  const firestore = db();
  const runRef = firestore.collection('runs').doc(runId);
  const aggRef = firestore.collection('publicAggregates').doc('research_v1');

  await firestore.runTransaction(async (tx) => {
    tx.set(runRef, runDoc);

    const inc = admin.firestore.FieldValue.increment;
    tx.set(
      aggRef,
      {
        totalRuns: inc(1),
        [`bySim.${sim}.runs`]: inc(1),
        [`byVariant.${variant}.runs`]: inc(1),
        updatedAt: now,
      },
      { merge: true }
    );
  });

  // Write timeline chunks (secondTicks & click ledger) in batches.
  const maxLen = Math.max(ticksArr.length, clicksArr.length);
  if (maxLen > 0) {
    const batch = firestore.batch();
    let chunkIndex = 0;
    for (let i = 0; i < maxLen; i += TIMELINE_CHUNK_SIZE) {
      const chunkRef = runRef.collection('timeline').doc(String(chunkIndex));
      batch.set(chunkRef, {
        index: chunkIndex,
        secondTicks: ticksArr.slice(i, i + TIMELINE_CHUNK_SIZE),
        clicks: clicksArr.slice(i, i + TIMELINE_CHUNK_SIZE),
      });
      chunkIndex += 1;
    }
    await batch.commit();
  }

  // The deep signals live in a sibling telemetry doc, server-only. The
  // secondTicks above already carry the battery and scroll trace on every
  // tick; this doc is the summary block (battery, scroll, hesitation,
  // context, adaptive trace) and the per-element dwell, which the run
  // document does not hold so it stays the six fields and nothing more.
  if (hasTelemetry) {
    const ext = (telemetryExt !== null && typeof telemetryExt === 'object') ? telemetryExt : null;
    const dwell = dwellKeys.length > 0 ? dwellObj : {};
    await runRef
      .collection('telemetry')
      .doc('0')
      .set({ ext, dwell, storedAt: now });
  }

  return res.status(201).json({ ok: true, id: runId });
});

// ---------------------------------------------------------------------------
// 3. POST /withdrawRun (POST only, replaces insecure GET)
// ---------------------------------------------------------------------------

exports.withdrawRun = onRequest({ cors: false }, async (req, res) => {
  if (!applyCors(req, res)) return;
  if (req.method !== 'POST') return deny(res, 405, 'Method not allowed. Use POST.');

  if (!(await verifyOptionalAppCheck(req))) {
    return deny(res, 401, 'Invalid App Check token.');
  }

  const ip = getClientIp(req);
  if (!checkRateLimit(`withdraw:${ip}`, 15, 60_000)) {
    return deny(res, 429, 'Too many requests.');
  }

  const code = req.body && typeof req.body.code === 'string' ? req.body.code.trim() : '';
  if (!TOKEN_RE.test(code)) {
    return deny(res, 400, 'Invalid or missing run code.');
  }

  const codeHash = sha256Hex(code);
  const firestore = db();
  const snap = await firestore
    .collection('runs')
    .where('codeHash', '==', codeHash)
    .where('withdrawn', '==', false)
    .limit(10)
    .get();

  if (snap.empty) {
    return deny(res, 404, 'No active run found under that code.');
  }

  const aggRef = firestore.collection('publicAggregates').doc('research_v1');
  const now = admin.firestore.FieldValue.serverTimestamp();

  await firestore.runTransaction(async (tx) => {
    const inc = admin.firestore.FieldValue.increment;
    for (const doc of snap.docs) {
      const data = doc.data();
      tx.update(doc.ref, { withdrawn: true, withdrawnAt: now });
      tx.set(
        aggRef,
        {
          totalRuns: inc(-1),
          [`bySim.${data.sim}.runs`]: inc(-1),
          [`byVariant.${data.variant}.runs`]: inc(-1),
          updatedAt: now,
        },
        { merge: true }
      );
    }
  });

  return res.status(200).json({ ok: true, withdrawnCount: snap.size });
});

// ---------------------------------------------------------------------------
// 4. GET /admin
// ---------------------------------------------------------------------------

const RUN_FIELDS = ['id', 'sim', 'variant', 'completed', 'total', 'satisfaction'];

async function authorizeAdmin(req) {
  const authz = req.headers.authorization || '';
  const bearer = authz.startsWith('Bearer ') ? authz.slice(7).trim() : '';

  const configuredKey = process.env.ADMIN_KEY || '';
  const providedKey = typeof req.headers['x-admin-key'] === 'string' ? req.headers['x-admin-key'] : '';
  if (configuredKey && providedKey && constantTimeEqual(providedKey, configuredKey)) {
    return { authorized: true, actor: 'admin-key' };
  }

  if (bearer) {
    try {
      const decoded = await admin.auth().verifyIdToken(bearer);
      const ownerUid = process.env.OWNER_UID || '';
      if (decoded.admin === true || (ownerUid && decoded.uid === ownerUid)) {
        return { authorized: true, actor: decoded.uid };
      }
    } catch (_) {
      // Invalid or expired ID token; fall through to deny.
    }
  }

  return { authorized: false, actor: null };
}

exports.admin = onRequest({ cors: false }, async (req, res) => {
  if (!applyCors(req, res)) return;
  if (req.method !== 'GET') return deny(res, 405, 'Method not allowed.');

  if (!(await verifyOptionalAppCheck(req))) {
    return deny(res, 401, 'Invalid App Check token.');
  }

  const authResult = await authorizeAdmin(req);
  if (!authResult.authorized) {
    return deny(res, 401, 'Not authorised.');
  }

  if (!checkRateLimit(`admin:${authResult.actor}`, 120, 60_000)) {
    return deny(res, 429, 'Too many requests.');
  }

  const firestore = db();

  const ACTIONS = {
    timeline: async () => {
      const runId = typeof req.query.runId === 'string' ? req.query.runId.trim() : '';
      if (!runId) return deny(res, 400, 'Missing runId.');
      const chunksSnap = await firestore
        .collection('runs')
        .doc(runId)
        .collection('timeline')
        .orderBy('index', 'asc')
        .get();
      const chunks = chunksSnap.docs.map((d) => d.data());
      return res.status(200).json({ runId, chunks });
    },
    list: async () => {
      // Cursor-based pagination (?limit=50&startAfter=<runId>)
      const limitParam = parseInt(String(req.query.limit || '50'), 10);
      const per = Number.isFinite(limitParam) ? Math.min(Math.max(1, limitParam), 100) : 50;
      const startAfterId = typeof req.query.startAfter === 'string' ? req.query.startAfter.trim() : '';

      let query = firestore.collection('runs').orderBy('createdAt', 'desc').limit(per);

      if (startAfterId) {
        const cursorDoc = await firestore.collection('runs').doc(startAfterId).get();
        if (!cursorDoc.exists) {
          return deny(res, 400, 'Invalid startAfter cursor.');
        }
        query = query.startAfter(cursorDoc);
      }

      const snap = await query.get();
      const runs = snap.docs.map((d) => {
        const v = d.data();
        const out = {};
        RUN_FIELDS.forEach((f) => {
          out[f] = v[f] !== undefined ? v[f] : null;
        });
        out.timelineEndpoint = `?action=timeline&runId=${encodeURIComponent(d.id)}`;
        return out;
      });

      const nextCursor = snap.docs.length === per ? snap.docs[snap.docs.length - 1].id : null;
      return res.status(200).json({ runs, per, nextCursor });
    },
  };

  const action = typeof req.query.action === 'string' && req.query.action ? req.query.action : 'list';
  const handler = Object.prototype.hasOwnProperty.call(ACTIONS, action) ? ACTIONS[action] : null;
  if (!handler) {
    return deny(res, 400, 'Unknown action.');
  }
  return handler();
});
