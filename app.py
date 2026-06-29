from http.server import HTTPServer, BaseHTTPRequestHandler

html = """
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>Python Web</title>

<style>
body{
    margin:0;
    display:flex;
    justify-content:center;
    align-items:center;
    height:100vh;
    font-family:Arial;
    background:linear-gradient(135deg,#1e3c72,#2a5298);
    color:white;
}

.card{
    background:rgba(255,255,255,0.15);
    backdrop-filter:blur(10px);
    padding:40px;
    border-radius:20px;
    text-align:center;
    box-shadow:0 0 25px rgba(255,255,255,.3);
}

button{
    padding:12px 25px;
    font-size:18px;
    border:none;
    border-radius:30px;
    cursor:pointer;
}

button:hover{
    background:cyan;
}

#time{
    font-size:28px;
    margin-top:20px;
}
</style>

</head>

<body>

<div class="card">

<h1>🐍 Python Website</h1>

<p>Website được tạo bằng <b>1 file Python duy nhất</b>.</p>

<button onclick="hello()">Nhấn vào đây</button>

<div id="time"></div>

</div>

<script>

function hello(){
    alert("Xin chào từ Python!");
}

function updateClock(){
    document.getElementById("time").innerHTML =
    new Date().toLocaleTimeString();
}

setInterval(updateClock,1000);
updateClock();

</script>

</body>
</html>
"""

class MyServer(BaseHTTPRequestHandler):

    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type","text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(html.encode("utf-8"))

server = HTTPServer(("localhost",8000),MyServer)

print("Website đang chạy...")
print("Mở trình duyệt và truy cập:")
print("http://localhost:8000")

server.serve_forever()