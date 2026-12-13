"""Server lokal kecil: python3 serve.py [port]. Kamera butuh http://localhost."""
import os
import sys
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

ROOT = os.path.dirname(os.path.abspath(__file__))


class Handler(SimpleHTTPRequestHandler):
    extensions_map = {
        **SimpleHTTPRequestHandler.extensions_map,
        ".js": "text/javascript",
        ".wasm": "application/wasm",
        ".woff2": "font/woff2",
    }

    def end_headers(self):
        self.send_header("Cache-Control", "no-cache")
        super().end_headers()

    def log_message(self, *args):
        pass


class Server(ThreadingHTTPServer):
    request_queue_size = 128  # bawaan 5: koneksi terputus saat browser meminta banyak berkas sekaligus


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 5178
    print(f"Photobooth siap di http://localhost:{port}  (Ctrl+C untuk berhenti)", flush=True)
    Server(("127.0.0.1", port), partial(Handler, directory=ROOT)).serve_forever()
