/* Cache public app files only. A storefront must never become the SPA fallback. */
var CACHE = "quietlayer-v32";
var SHELL = [
  "/", "/index.html", "/assets/site.css?v=32", "/assets/simspec.js?v=32",
  "/assets/psych_engine.js?v=32", "/assets/tactic_diagrams.js?v=32",
  "/assets/company_visuals.js?v=32", "/assets/app.js?v=32",
  "/assets/firebase-config.js", "/icon.svg", "/manifest.webmanifest"
];

self.addEventListener("install", function (event) {
  event.waitUntil(caches.open(CACHE).then(function (cache) {
    return cache.addAll(SHELL);
  }).then(function () { return self.skipWaiting(); }));
});

self.addEventListener("activate", function (event) {
  event.waitUntil(caches.keys().then(function (keys) {
    return Promise.all(keys.filter(function (key) {
      return key.indexOf("quietlayer-v") === 0 && key !== CACHE;
    }).map(function (key) { return caches.delete(key); }));
  }).then(function () { return self.clients.claim(); }));
});

self.addEventListener("fetch", function (event) {
  var request = event.request;
  var url = new URL(request.url);
  if (request.method !== "GET" || url.origin !== location.origin) return;

  var path = url.pathname;
  var publicFile = ["/assets/", "/catalogue/", "/simulator/"].some(function (prefix) {
    return path.indexOf(prefix) === 0;
  }) || path === "/manifest.webmanifest" || path === "/icon.svg";
  var navigation = request.mode === "navigate";
  var shellPage = navigation && !publicFile &&
    (path === "/index.html" || !path.split("/").pop().includes("."));
  if (!publicFile && !shellPage) return;
  // The simulator reads the condition from location.search. The static file is identical.
  var key = shellPage ? "/" : (path.indexOf("/simulator/") === 0 ? path : request);
  var online = fetch(request);
  var cache = caches.open(CACHE);
  event.waitUntil(online.then(function (response) {
    if (!response.ok || response.redirected) return;
    var copy = response.clone();
    return cache.then(function (store) { return store.put(key, copy); });
  }).catch(function () { /* A full cache must not block an online response. */ }));
  event.respondWith(online.catch(function () {
    return cache.then(function (store) { return store.match(key); }).then(function (hit) {
      if (hit) return hit;
      if (path.endsWith(".json")) {
        return new Response('{"offline":true}', { status:503, headers:{"Content-Type":"application/json"} });
      }
      return new Response("Offline. Reconnect to load this file.", {
        status:503, headers:{"Content-Type":"text/plain; charset=utf-8"}
      });
    });
  }));
});
