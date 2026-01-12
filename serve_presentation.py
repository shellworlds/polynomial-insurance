#!/usr/bin/env python3
"""
Simple HTTP server to serve the Polynomial Insurance presentation
"""
import http.server
import socketserver
import webbrowser
import os

PORT = 8080
DIRECTORY = "."

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)
    
    def end_headers(self):
        # Add CORS headers
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        super().end_headers()

def main():
    os.chdir(DIRECTORY)
    
    print(f"🌐 Starting Polynomial Insurance Presentation Server...")
    print(f"📍 Serving from: {os.getcwd()}")
    print(f"🔗 Investor Deck: http://localhost:{PORT}/polynomial_investor_deck_updated.html")
    print(f"📊 Charts Page: http://localhost:{PORT}/charts_page.html")
    print("")
    print("💡 Opening investor deck in browser...")
    print("💡 Press Ctrl+C to stop the server")
    print("="*60)
    
    # Open the investor deck in browser
    webbrowser.open(f'http://localhost:{PORT}/polynomial_investor_deck_updated.html')
    
    # Start the server
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print(f"🚀 Server running at http://localhost:{PORT}")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n🛑 Server stopped.")
            httpd.server_close()

if __name__ == "__main__":
    main()
