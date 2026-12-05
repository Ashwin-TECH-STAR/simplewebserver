# EX01 Developing a Simple Webserver
## Date:5/12/26

## AIM:
To develop a simple webserver to serve html pages and display the Windows Specifications of your Laptop.

## DESIGN STEPS:
### Step 1: 
HTML content creation.

### Step 2:
Design of webserver workflow.

### Step 3:
Implementation using Python code.

### Step 4:
Import the necessary modules.

### Step 5:
Define a custom request handler.

### Step 6:
Start an HTTP server on a specific port.

### Step 7:
Run the Python script to serve web pages.

### Step 8:
Serve the HTML pages.

### Step 9:
Start the server script and check for errors.

### Step 10:
Open a browser and navigate to http://127.0.0.1:8000 (or the assigned port).

## PROGRAM:
...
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
...



## OUTPUT:
![alt text](<Screenshot 2026-12-05 193855.png>) 
![alt text](<Screenshot 2026-12-05 193835.png>)


## RESULT:
The program for implementing simple webserver is executed successfully.
