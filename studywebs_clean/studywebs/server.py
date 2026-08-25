from __future__ import annotations
import http.server, socketserver, urllib.parse, re, os, webbrowser
from pathlib import Path

ROOT=Path(__file__).resolve().parent
HOST="127.0.0.1"
PORT=8765
SITE_RE=re.compile(r"^site(?:0[1-9]|1[0-9]|20)$",re.I)

def inject(html,site,focus=False):
    base=f'<base href="/{site}/">'
    css='<link rel="stylesheet" href="/assets/viewer.css">'
    if re.search(r"<head\b[^>]*>",html,re.I):
        html=re.sub(r"(<head\b[^>]*>)",r"\1"+base+css,html,count=1,flags=re.I)
    else:
        html="<head>"+base+css+"</head>"+html
    ui = '<div id="algstudy-toolbar"><button id="algstudy-back">&larr; Algebra.study</button><button id="algstudy-full" class="primary">&#x26F6; Fullscreen</button><button id="algstudy-hide">&times;</button></div>'
    if focus:
        ui += '<div id="algstudy-focus"><div><h2>Enter fullscreen?</h2><p>Your website stays as the real page - no iframe.</p><button id="algstudy-focus-full" class="primary">Enter Fullscreen</button><button id="algstudy-focus-cancel">Not now</button></div></div>'
    ui += '<script src="/assets/viewer.js"></script>'
    if re.search(r"</body\s*>",html,re.I):
        html=re.sub(r"</body\s*>",ui+"</body>",html,count=1,flags=re.I)
    else: html+=ui
    return html

class Handler(http.server.SimpleHTTPRequestHandler):
    def translate_path(self,path):
        path=urllib.parse.urlparse(path).path
        parts=[p for p in urllib.parse.unquote(path).split("/") if p not in ("",".","..")]
        p=ROOT
        for part in parts:p/=part
        return str(p)
    def do_GET(self):
        parsed=urllib.parse.urlparse(self.path)
        m=re.fullmatch(r"/view/([^/]+)/?",parsed.path)
        if m and SITE_RE.fullmatch(m.group(1)):
            site=m.group(1); f=ROOT/site/"index.html"
            if not f.exists(): return self.send_error(404)
            html=f.read_text(encoding="utf-8",errors="replace")
            focus=urllib.parse.parse_qs(parsed.query).get("focus",["0"])[0]=="1"
            out=inject(html,site,focus).encode("utf-8")
            self.send_response(200); self.send_header("Content-Type","text/html; charset=utf-8")
            self.send_header("Cache-Control","no-store"); self.send_header("Content-Length",str(len(out)))
            self.end_headers(); self.wfile.write(out); return
        if parsed.path=="/": self.path="/index.html"
        return super().do_GET()
    def log_message(self,*args): pass

class Server(socketserver.ThreadingTCPServer): allow_reuse_address=True

if __name__=="__main__":
    os.chdir(ROOT)
    url=f"http://{HOST}:{PORT}/"
    print("Algebra.study running at",url)
    print("Press Ctrl+C to stop.")
    webbrowser.open(url)
    with Server((HOST,PORT),Handler) as s:
        try:s.serve_forever()
        except KeyboardInterrupt:pass
