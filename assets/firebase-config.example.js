/**
 * Public Firebase client configuration template for The Quiet Layer.
 *
 * Copy to `assets/firebase-config.js` (or inject at deploy time) and fill in
 * your Firebase project's public web app values.
 *
 * SECURITY: Only public client identifiers belong here. Never place service
 * account credentials, ADMIN_KEY, or private API secrets in this file.
 */
window.QL_FIREBASE = {
  apiKey: 'YOUR_FIREBASE_WEB_API_KEY',
  authDomain: 'YOUR_PROJECT_ID.firebaseapp.com',
  projectId: 'YOUR_PROJECT_ID',
  appId: 'YOUR_FIREBASE_WEB_APP_ID',
  // Base URL of your deployed Cloud Functions v2 endpoints (no trailing slash)
  adminUrl: 'https://us-central1-YOUR_PROJECT_ID.cloudfunctions.net',
  // Optional reCAPTCHA v3 / Enterprise site key for Firebase App Check
  appCheckSiteKey: '',
};
