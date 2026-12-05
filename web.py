from http.server import HTTPServer, BaseHTTPRequestHandler

content = """
<!DOCTYPE html>
<html>
    <head>
        <title>Student Details</title>
    </head>
    <body>
        <h2 align="center">STUDENT DETAILS-25016526</h2>

        <table border="1" cellspacing="2" cellpadding="20" align="center">
            <tr>
                <th>S.No</th>
                <th>Student Information</th>
                <th>Description</th>
            </tr>
            <tr>
                <td>1</td>
                <td>Name</td>
                <td>Ashwin M</td>
            </tr>
            <tr>
                <td>2</td>
                <td>Department</td>
                <td>Artificial Intelligence and Machine Learning</td>
            </tr>
            <tr>
                <td>3</td>
                <td>College</td>
                <td>Saveetha Engineering College</td>
            </tr>
            <tr>
                <td>4</td>
                <td>Programming Language</td>
                <td>Python</td>
            </tr>
            <tr>
                <td>5</td>
                <td>Skills</td>
                <td>Python and SQL</td>
            </tr>
        </table>
    </body>
</html>
"""

class myhandler(BaseHTTPRequestHandler):
    def do_GET(self):
        print("request received")
        self.send_response(200)
        self.send_header('content-type', 'text/html; charset=utf-8')
        self.end_headers()
        self.wfile.write(content.encode())

server_address = ('', 8000)
httpd = HTTPServer(server_address, myhandler)

print("my webserver is running...")
httpd.serve_forever()