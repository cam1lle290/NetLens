
import socket
import time

HOST = "127.0.0.1"
PORT = 55000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.settimeout(3)

client.connect((HOST, PORT))

print("Connected to TCP Server")

message = "Hello from NetLens"

start_time = time.perf_counter()

client.sendall(message.encode())

data = client.recv(1024)

end_time = time.perf_counter()

rtt = (end_time - start_time) * 1000

print("Sent:", message)
print("Received:", data.decode())
print(f"TCP RTT: {rtt:.3f} ms")

client.close()
