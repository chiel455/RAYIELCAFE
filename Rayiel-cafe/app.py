"""
RAYIEL CAFE - Server Lokal
Cara menjalankan di VS Code:
  1. Buka folder ini di VS Code
  2. Jalankan:  python app.py
  3. Buka browser: http://localhost:8000

Alternatif tanpa file ini: klik kanan index.html -> "Open with Live Server".
"""
import http.server
import socketserver
import webbrowser
import os

PORT = 8000
os.chdir(os.path.dirname(os.path.abspath(__file__)))

class Handler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print("=" * 44)
    print("  RAYIEL CAFE berjalan di http://localhost:%d" % PORT)
    print("  Tekan Ctrl+C untuk berhenti")
    print("=" * 44)
    try:
        webbrowser.open("http://localhost:%d" % PORT)
    except Exception:
        pass
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServer dihentikan. Sampai jumpa!")