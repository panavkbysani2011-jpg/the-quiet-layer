/* The Quiet Layer service worker, T58.
   The catalogue is offline. The shell is network first, the catalogue
   JSON is cache first, the sims are network first with a cache fall
   back. Nothing in here writes data. */

var CACHE = "quietlayer-v2";
var SHELL = [
  "/", "/index.html",
  "/assets/site.css", "/assets/simspec.js", "/assets/app.js",
  "/icon.svg", "/manifest.webmanifest"
];

self.addEventListener("install", function (e) {
  e.waitUntil(caches.open(CACHE).then(function (c) { return c.addAll(SHELL); }));
});

self.addEventListener("activate", function (e) {
  e.waitUntil(caches.keys().then(function (keys) {
    return Promise.all(keys.filter(function (k) { return k !== CACHE; })
      .map(function (k) { return caches.delete(k); }));
  }));
});

self.addEventListener("fetch", function (e) {
  var req = e.request;
  if (req.method !== "GET") return;
  var url = new URL(req.url);
  if (url.origin !== location.origin) return;

  // the catalogue data, cache first, refresh in the background
  if (url.pathname.indexOf("/assets/catalogue/") === 0) {
    e.respondWith(caches.open(CACHE).then(function (c) {
      return c.match(req).then(function (hit) {
        var net = fetch(req).then(function (res) {
          if (res.ok) c.put(req, res.clone());
          return res;
        }).catch(function () { return hit; });
        return hit || net;
      });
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
