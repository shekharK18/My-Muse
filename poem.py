from http.server import BaseHTTPRequestHandler
import json

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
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