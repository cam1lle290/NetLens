import socket
HOST = "127.0.0.1"
PORT = 55000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind((HOST, PORT))
server.listen(5)

print(f"TCP Server running on {HOST}:{PORT}")

while True:
    conn, addr = server.accept()
    
    print(f"Client connected: {addr}")
    
    with conn:
        while True:
            data = conn.recv(1024)
            
            if not data:
                break
            
            print("Received:", data.decode())
            conn.sendall(data)