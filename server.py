import http.server
import os

class RewriteHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        # Remove trailing slash except for root
        path = self.path.split('?')[0].split('#')[0]

        # If path has no extension and is not a directory, try .html
        if not os.path.splitext(path)[1] and path != '/':
            html_path = path.rstrip('/') + '.html'
            file_path = os.path.join(os.getcwd(), html_path.lstrip('/'))
            if os.path.isfile(file_path):
                self.path = html_path

        return super().do_GET()

if __name__ == '__main__':
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    server = http.server.HTTPServer(('', 8090), RewriteHandler)
    print("Server running at http://localhost:8090")
    server.serve_forever()
