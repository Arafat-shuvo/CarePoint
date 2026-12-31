"""Run the CarePoint static healthcare website locally."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import os

ROOT = Path(__file__).resolve().parent
PORT = int(os.environ.get("PORT", "8000"))

class CarePointHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

if __name__ == "__main__":
    print(f"CarePoint is running at http://localhost:{PORT}")
    print("Press Ctrl+C to stop the server.")
    ThreadingHTTPServer(("0.0.0.0", PORT), CarePointHandler).serve_forever()
