# Local static server + PNG receiver for render.html (writes POSTs under ./img or ./tmp only). Run: python server.py PORT
import http.server, sys, os
ROOT = os.path.dirname(os.path.abspath(__file__))
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def end_headers(s): s.send_header('Cache-Control', 'no-store'); super().end_headers()
    def do_POST(s):
        n = int(s.headers.get('Content-Length', 0)); data = s.rfile.read(n)
        p = os.path.normpath(s.path.lstrip('/'))
        if p.split(os.sep)[0] not in ('img', 'tmp') or '..' in p: s.send_response(403); s.end_headers(); return
        os.makedirs(os.path.join(ROOT, os.path.dirname(p)), exist_ok=True)
        open(os.path.join(ROOT, p), 'wb').write(data); s.send_response(200); s.end_headers(); s.wfile.write(b'ok')
    def log_message(s, *a): pass
http.server.ThreadingHTTPServer(('127.0.0.1', int(sys.argv[1])), H).serve_forever()
