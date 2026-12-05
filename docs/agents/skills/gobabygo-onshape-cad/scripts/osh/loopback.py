# Loopback CORS server for the Onshape tab (skill copy of scratchpad l32/srv32.py, which merged fsserve/serve.py + fsserve/stlsink.py).
#   GET  /f/<name>    -> serves <dir>/<name>   (the .fs to push, any text)
#   POST /put/<name>  -> stores the body in <dir>/<name>  (STL / zip exports, bg() results as <name>.json)
#   POST /gov/<op>    -> the shared API governor (governor.py: acquire / report / lock / unlock / expected / gate / record / status).
#                        Its state is in <cache>/gbg-onshape, shared by every lane's loopback under an flock. helpers.js gfetch
#                        refuses every Onshape call when this endpoint can't be reached (fail closed).
# Loopback only (127.0.0.1), CORS + Private-Network-Access headers for https://cad.onshape.com. Names are basename-only and sanitised.
# usage: python3 loopback.py <dir> [port]       (normally started / stopped by loopback.sh)
import http.server, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import governor
D = os.path.abspath(sys.argv[1]); PORT = int(sys.argv[2]) if len(sys.argv) > 2 else 4432
os.makedirs(D, exist_ok=True)
def safe(n):
    n = os.path.basename(n.replace('%20', ' '))
    return re.sub(r'[^A-Za-z0-9._ ()-]+', '_', n)[:160]
class H(http.server.BaseHTTPRequestHandler):
    def hdr(self):
        self.send_header('Access-Control-Allow-Origin', 'https://cad.onshape.com')
        self.send_header('Access-Control-Allow-Private-Network', 'true')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', '*')
        self.send_header('Cache-Control', 'no-store')
    def do_OPTIONS(self):
        self.send_response(204); self.hdr(); self.end_headers()
    def path_of(self, pre):
        n = safe(self.path.split('?')[0][len(pre):])
        return os.path.join(D, n) if n else None
    def do_GET(self):
        p = self.path_of('/f/') if self.path.startswith('/f/') else None
        if not p or not os.path.exists(p): self.send_response(404); self.hdr(); self.end_headers(); return
        b = open(p, 'rb').read()
        self.send_response(200); self.hdr(); self.send_header('Content-Type', 'text/plain; charset=utf-8')
        self.send_header('Content-Length', str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_POST(self):
        if self.path.startswith('/gov/'):
            try:
                body = json.loads(self.rfile.read(int(self.headers.get('Content-Length', 0))) or b'{}')
                code, out = governor.handle(safe(self.path.split('?')[0][5:]), body, D)
            except Exception as e:                       # a governor fault is a refusal, never a silent OK
                code, out = 500, {'ok': False, 'why': 'governor error: %r' % e}
            b = json.dumps(out).encode()
            self.send_response(code); self.hdr(); self.send_header('Content-Type', 'application/json')
            self.send_header('Content-Length', str(len(b))); self.end_headers(); self.wfile.write(b); return
        p = self.path_of('/put/') if self.path.startswith('/put/') else None
        if not p: self.send_response(404); self.hdr(); self.end_headers(); return
        b = self.rfile.read(int(self.headers.get('Content-Length', 0)))
        tmp = p + '.part'; open(tmp, 'wb').write(b); os.replace(tmp, p)   # atomic: a waiter never sees half a file
        self.send_response(200); self.hdr(); self.end_headers(); self.wfile.write(str(len(b)).encode())
    def log_message(self, *a): pass
http.server.HTTPServer(('127.0.0.1', PORT), H).serve_forever()
