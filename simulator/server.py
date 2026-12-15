"""Simulador sintético, exclusivamente local. Python 3."""
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs

class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        if self.path != "/recepcion_datos_4.cgi":
            self.send_error(404)
            return
        try:
            n = int(self.headers.get("Content-Length", "0"))
            if not 0 < n <= 4096:
                raise ValueError()
            params = parse_qs(self.rfile.read(n).decode("ascii"))
        except (ValueError, UnicodeError):
            self.send_error(400)
            return
        op = params.get("idOperacion", [""])[0]
        if op == "1002":
            body = "on_off=0\nestado=0\ntemperatura=20.0\n"
        elif op == "1079":
            body = "alarma_simulada=0\n"
        else:
            self.send_error(501, "Operation not simulated")
            return
        data = body.encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

if __name__ == "__main__":
    print("SIMULACION: http://127.0.0.1:8000")
    HTTPServer(("127.0.0.1", 8000), Handler).serve_forever()
