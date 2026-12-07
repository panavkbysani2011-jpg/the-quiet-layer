/* The Quiet Layer service worker, T58.
   The catalogue is offline. The shell is network first, the catalogue
   JSON is cache first, the sims are network first with a cache fall
   back. Nothing in here writes data. */

var CACHE = "quietlayer-v5";
var SHELL = [
  "/", "/index.html",
  "/assets/site.css?v=5", "/assets/simspec.js?v=5", "/assets/app.js?v=5",
  "/icon.svg", "/manifest.webmanifest"
];

self.addEventListener("install", function (e) {
  self.skipWaiting();
  e.waitUntil(caches.open(CACHE).then(function (c) { return c.addAll(SHELL); }));
});

self.addEventListener("activate", function (e) {
  e.waitUntil(
    caches.keys().then(function (keys) {
      return Promise.all(keys.filter(function (k) { return k !== CACHE; })
        .map(function (k) { return caches.delete(k); }));
    }).then(function () { return self.clients.claim(); })
  );
});

self.addEventListener("fetch", function (e) {
  var req = e.request;
  if (req.method !== "GET") return;
  var url = new URL(req.url);
  if (url.origin !== location.origin) return;

  // Network-first for shell and assets so live browsers never stay stuck on stale JS/CSS.
  if (url.pathname === "/" || url.pathname === "/index.html" || url.pathname.indexOf("/assets/") === 0) {
    e.respondWith(fetch(req).then(function (res) {
      if (res && res.ok) {
        var copy = res.clone();
        caches.open(CACHE).then(function (c) { c.put(req, copy); });
      }
      return res;
    }).catch(function () {
      return caches.match(req).then(function (hit) { return hit || caches.match("/"); });
    }));
    return;
  }

  // a page. Network first, cache is the offline fallback.
  if (req.mode === "navigate") {
    e.respondWith(fetch(req).then(function (res) {
      var copy = res.clone();
      caches.open(CACHE).then(function (c) { c.put("/", copy); });
      return res;
    }).catch(function () {
      return caches.match("/").then(function (hit) { return hit || caches.match(req); });
    }));
    return;
  }

  // the sims and the static catalogue pages
  if (url.pathname.indexOf("/simulator/") === 0 || url.pathname.indexOf("/catalogue/") === 0) {
    e.respondWith(fetch(req).then(function (res) {
      if (res.ok) {
        var copy = res.clone();
        caches.open(CACHE).then(function (c) { c.put(req, copy); });
      }
      return res;
    }).catch(function () { return caches.match(req); }));
  }
});
