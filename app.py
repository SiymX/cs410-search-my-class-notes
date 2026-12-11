"""Local browser UI and CLI for Search My Class Notes. Python standard library."""
import argparse
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse
from search import SearchIndex, load_documents

ROOT = Path(__file__).resolve().parent


def create_handler(index):
    class Handler(BaseHTTPRequestHandler):
        def send(self, status, body, content_type='application/json; charset=utf-8'):
            self.send_response(status)
            self.send_header('Content-Type', content_type)
            self.send_header('Content-Length', str(len(body)))
            self.send_header('Cache-Control', 'no-store')
            self.send_header('X-Content-Type-Options', 'nosniff')
            self.send_header('Content-Security-Policy', "default-src 'self'; script-src 'self'; style-src 'self'; connect-src 'self'; object-src 'none'; frame-ancestors 'none'; base-uri 'none'")
            self.end_headers()
            self.wfile.write(body)

        def json(self, status, data):
            self.send(status, json.dumps(data, ensure_ascii=False).encode('utf-8'))

        def do_GET(self):
            parsed = urlparse(self.path)
            assets = {'/': ('index.html', 'text/html; charset=utf-8'),
                      '/style.css': ('style.css', 'text/css; charset=utf-8'),
                      '/ui.js': ('ui.js', 'text/javascript; charset=utf-8'),
                      '/references': ('references.html', 'text/html; charset=utf-8')}
            if parsed.path in assets:
                name, content_type = assets[parsed.path]
                self.send(200, (ROOT / 'web' / name).read_bytes(), content_type)
            elif parsed.path == '/api/stats':
                self.json(200, index.stats())
            elif parsed.path == '/api/search':
                params = parse_qs(parsed.query)
                query = params.get('q', [''])[0]
                if len(query) > 500:
                    self.json(400, {'error': 'Keep the query under 501 characters.'})
                    return
                try:
                    k = int(params.get('k', ['5'])[0])
                    self.json(200, {'query': query, 'bm25': index.search(query, 'bm25', k),
                                    'tfidf': index.search(query, 'tfidf', k)})
                except ValueError as error:
                    self.json(400, {'error': str(error)})
            else:
                self.json(404, {'error': 'Not found'})

    return Handler


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--corpus', default=str(ROOT / 'data/source_notes.json'))
    parser.add_argument('--port', type=int, default=8765)
    parser.add_argument('--k1', type=float, default=1.2)
    parser.add_argument('--b', type=float, default=.75)
    parser.add_argument('--query', help='Print results in the terminal instead of starting the UI')
    parser.add_argument('--method', choices=['bm25', 'tfidf'], default='bm25')
    parser.add_argument('--k', type=int, default=5)
    args = parser.parse_args()
    try:
        index = SearchIndex(load_documents(args.corpus), args.k1, args.b)
    except (ValueError, OSError) as error:
        parser.error(str(error))
    if args.query is not None:
        print(json.dumps(index.search(args.query, args.method, args.k), ensure_ascii=False, indent=2))
        return
    server = ThreadingHTTPServer(('127.0.0.1', args.port), create_handler(index))
    print(f"Search My Class Notes: http://127.0.0.1:{args.port}", flush=True)
    print(f"Loaded {len(index.documents)} sections from {args.corpus}. Ctrl+C stops the server.", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == '__main__':
    main()
