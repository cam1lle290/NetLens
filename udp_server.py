
import socket
import argparse

HOST = "127.0.0.1"
PORT = 55001

parser = argparse.ArgumentParser()
parser.add_argument("--drop-every", type=int, default=0)
args = parser.parse_args()

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind((HOST, PORT))

packet_count = 0

print(f"UDP Server running on {HOST}:{PORT}")
print(f"Drop every: {args.drop_every}")

while True:
    data, addr = server.recvfrom(1024)

    packet_count += 1

    print(f"Packet #{packet_count}: {data.decode()}")

    if args.drop_every > 0 and packet_count % args.drop_every == 0:
        print(f"[DROPPED RESPONSE] #{packet_count}")
        continue

    server.sendto(data, addr)
    print("[SUCCESS] Response sent")
