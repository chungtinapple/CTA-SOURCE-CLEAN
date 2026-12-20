import http.server,gzip,pathlib,mimetypes,threading,functools
GZ={'.html','.css','.js','.json','.svg','.webmanifest','.txt','.xml'}
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(*a):pass
    def do_GET(self):
        p=pathlib.Path(self.translate_path(self.path.split('?')[0]))
        if p.is_dir():p=p/'index.html'
        if not p.is_file():self.send_error(404);return
        d=p.read_bytes();ct=mimetypes.guess_type(str(p))[0] or 'application/octet-stream'
        if p.suffix=='.woff2':ct='font/woff2'
        h={'Content-Type':ct+('; charset=utf-8' if ct.startswith('text') or 'json' in ct or 'javascript' in ct else ''),'Access-Control-Allow-Origin':'*'}
        if p.suffix in GZ: d=gzip.compress(d,6);h['Content-Encoding']='gzip'
        self.send_response(200)
        for k,v in h.items():self.send_header(k,v)
        self.send_header('Content-Length',str(len(d)));self.end_headers();self.wfile.write(d)

def serve(root):
    srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=str(root)));threading.Thread(target=srv.serve_forever,daemon=True).start();return srv.server_address[1]
