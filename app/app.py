
import json
from http.server import BaseHTTPRequestHandler, HTTPServer


class SecureSupplyChainApp(BaseHTTPRequestHandler):

    def send_json(self, status_code, data):
        response = json.dumps(data).encode("utf-8")

        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(response)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()

        self.wfile.write(response)

    def do_GET(self):
        if self.path == "/":
            self.send_json(200, {
                "application": "Secure Software Supply Chain",
                "status": "running",
                "security": "DevSecOps pipeline enabled"
            })

        elif self.path == "/health":
            self.send_json(200, {
                "status": "healthy"
            })

        else:
            self.send_json(404, {
                "error": "Not found"
            })

    def log_message(self, format, *args):
        print(f"[HTTP] {self.address_string()} - {format % args}")


if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 5001), SecureSupplyChainApp)
    print("Secure Software Supply Chain application running on port 5001")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nApplication stopped")
        server.server_close()
