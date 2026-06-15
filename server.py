import http.server
import socketserver
import webbrowser
import json
import random
import time
from urllib.parse import urlparse

PORT = 8000

class DevOpsFashionHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        # This entirely disables browser caching! You will always see your latest changes.
        self.send_header("Cache-Control", "no-cache, no-store, must-revalidate")
        self.send_header("Pragma", "no-cache")
        self.send_header("Expires", "0")
        super().end_headers()

    def do_GET(self):
        parsed_path = urlparse(self.path)
        
        # Our Custom Python API Endpoint!
        if parsed_path.path == '/api/poem':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            
            poem = "You turn fabric into art, while I turn code into reliability—but somehow, you've designed the most beautiful place my heart calls home.\n\nIn every pattern you create and every system I build, I find the same truth: nothing is more perfectly crafted than us."
            
            response = {
                "status": "success",
                "muse": "Amrita",
                "poem": poem
            }
            self.wfile.write(json.dumps(response).encode('utf-8'))
            
        # Route the root URL to your HTML file
        elif parsed_path.path == '/':
            self.path = '/main.html'
            return http.server.SimpleHTTPRequestHandler.do_GET(self)
        else:
            return http.server.SimpleHTTPRequestHandler.do_GET(self)

if __name__ == "__main__":
    with socketserver.TCPServer(("", PORT), DevOpsFashionHandler) as httpd:
        print(f"🚀 Deployment Server Started on port {PORT}...")
        print("Waiting 1 second to spin up infrastructure...")
        time.sleep(1)
        print("Opening browser for Amrita's experience...")
        webbrowser.open(f"http://localhost:{PORT}")
        httpd.serve_forever()