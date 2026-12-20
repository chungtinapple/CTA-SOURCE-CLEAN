#!/usr/bin/env python3
"""Read-only static preview. Loopback only; no installation or external request."""
from pathlib import Path
import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

def main():
    parser=argparse.ArgumentParser(description='CHUNG TIN APPLE — local preview, not a backend')
    parser.add_argument('--port',type=int,default=8000)
    parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]/'ban-dang')
    args=parser.parse_args()
    if not 1024<=args.port<=65535:parser.error('Port must be between 1024 and 65535')
    root=args.root.resolve()
    if not (root/'index.html').is_file():parser.error('Public folder with index.html is required')
    class PreviewHandler(SimpleHTTPRequestHandler):
        def list_directory(self,path):self.send_error(403,'Directory listing disabled');return None
        def end_headers(self):
            self.send_header('Cache-Control','no-store')
            self.send_header('X-Content-Type-Options','nosniff')
            self.send_header('X-Robots-Tag','noindex, nofollow')
            super().end_headers()
    with ThreadingHTTPServer(('127.0.0.1',args.port),partial(PreviewHandler,directory=str(root))) as server:
        print(f'LOCAL PREVIEW: http://127.0.0.1:{args.port}/ — Stop: Ctrl+C',flush=True)
        print('Khong phai backend. Khong nhan don, thanh toan hoac gui du lieu Google.',flush=True)
        try:server.serve_forever()
        except KeyboardInterrupt:print('\nStopped.',flush=True)
if __name__=='__main__':main()
