from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import os
import socket
import datetime

# ============================================
# Application Configuration
# ============================================

APP_VERSION  = os.environ.get("APP_VERSION", "1.0.0")
APP_ENV      = os.environ.get("APP_ENV", "development")
APP_NAME     = os.environ.get("APP_NAME", "Capstone App")

# ============================================
# Request Handler
# ============================================

class CapstoneHandler(BaseHTTPRequestHandler):

    def log_message(self, format, *args):
        timestamp = datetime.datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[{timestamp}] {format % args}")

    def do_GET(self):
        if self.path == "/health":
            self.health()
        elif self.path == "/info":
            self.info()
        else:
            self.home()

    def health(self):
        self.send_response(200)
        self.send_header("Content-type", "application/json")
        self.end_headers()
        body = {
            "status":    "healthy",
            "version":   APP_VERSION,
            "timestamp": datetime.datetime.utcnow().isoformat()
        }
        self.wfile.write(json.dumps(body).encode())

    def info(self):
        self.send_response(200)
        self.send_header("Content-type", "application/json")
        self.end_headers()
        body = {
            "name":        APP_NAME,
            "version":     APP_VERSION,
            "environment": APP_ENV,
            "hostname":    socket.gethostname(),
            "timestamp":   datetime.datetime.utcnow().isoformat()
        }
        self.wfile.write(json.dumps(body).encode())

    def home(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        html = f"""<!DOCTYPE html>
<html>
<head>
  <title>{APP_NAME}</title>
  <style>
    body {{
      font-family: Arial, sans-serif;
      max-width: 700px;
      margin: 60px auto;
      padding: 20px;
      background: #f5f5f5;
    }}
    h1 {{ color: #232f3e; }}
    table {{
      width: 100%;
      border-collapse: collapse;
      background: white;
      border-radius: 8px;
      overflow: hidden;
      box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }}
    td {{
      padding: 14px 20px;
      border-bottom: 1px solid #eee;
    }}
    td:first-child {{
      font-weight: bold;
      color: #666;
      width: 200px;
    }}
    .badge {{
      display: inline-block;
      padding: 4px 12px;
      border-radius: 20px;
      font-size: 12px;
      background: #232f3e;
      color: white;
    }}
    .links {{
      margin-top: 20px;
      padding: 16px;
      background: white;
      border-radius: 8px;
    }}
    a {{ color: #232f3e; margin-right: 16px; }}
  </style>
</head>
<body>
  <h1>{APP_NAME}</h1>
  <p><span class="badge">v{APP_VERSION}</span></p>
  <table>
    <tr><td>Application</td><td>{APP_NAME}</td></tr>
    <tr><td>Version</td><td>{APP_VERSION}</td></tr>
    <tr><td>Environment</td><td>{APP_ENV}</td></tr>
    <tr><td>Hostname</td><td>{socket.gethostname()}</td></tr>
    <tr><td>Time (UTC)</td><td>{datetime.datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S")}</td></tr>
  </table>
  <div class="links">
    <strong>API Endpoints:</strong>
    <a href="/health">/health</a>
    <a href="/info">/info</a>
  </div>
</body>
</html>"""
        self.wfile.write(html.encode())

# ============================================
# Start Server
# ============================================

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    print(f"Starting {APP_NAME} v{APP_VERSION}")
    print(f"Environment: {APP_ENV}")
    print(f"Listening on port {port}")
    server = HTTPServer(("0.0.0.0", port), CapstoneHandler)
    server.serve_forever()