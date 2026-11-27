
import socket
import time

HOST = "127.0.0.1"
PORT = 55001

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
client.settimeout(3)

message = "Hello from NetLens UDP"

try:
    start_time = time.perf_counter()

    client.sendto(message.encode(), (HOST, PORT))

    data, addr = client.recvfrom(1024)

    end_time = time.perf_counter()

    rtt = (end_time - start_time) * 1000

    print("Sent:", message)
    print("Received:", data.decode())
    print(f"UDP RTT: {rtt:.3f} ms")

except socket.timeout:
    print("UDP response timeout")

finally:
    client.close()
