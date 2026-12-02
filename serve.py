#!/usr/bin/env python3
"""Local static server for web/ with SPA fallback to index.html."""
import http.server
import os

WEB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "web")
PORT = 8080


class SPAHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=WEB, **kwargs)

    def end_headers(self):
        self.send_header("Cache-Control", "no-cache, no-store, must-revalidate")
        super().end_headers()

    def send_head(self):
        path = self.translate_path(self.path)
        if not os.path.exists(path):
            # Fallback to index.html for SPA routes (e.g. /lab, /catalog, /scorecard)
            self.path = "/index.html"
        return super().send_head()


if __name__ == "__main__":
    http.server.ThreadingHTTPServer.allow_reuse_address = True
    with http.server.ThreadingHTTPServer(("127.0.0.1", PORT), SPAHandler) as httpd:
        print(f"Serving {WEB} at http://localhost:{PORT} (SPA fallback enabled)")
        httpd.serve_forever()
