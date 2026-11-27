
import socket
import time
import statistics

HOST = "127.0.0.1"
TCP_PORT = 55000
UDP_PORT = 55001


def measure_tcp(message):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.settimeout(1)
        client.connect((HOST, TCP_PORT))

        start = time.perf_counter()
        client.sendall(message)

        data = b""

        while len(data) < len(message):
            chunk = client.recv(len(message) - len(data))

            if not chunk:
                raise ConnectionError("Server closed connection")

            data += chunk

        if data != message:
            raise ValueError("Invalid TCP response")

        return (time.perf_counter() - start) * 1000


def measure_udp(message):
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as client:
        client.settimeout(1)

        start = time.perf_counter()
        client.sendto(message, (HOST, UDP_PORT))

        data, addr = client.recvfrom(1024)

        if data != message or addr != (HOST, UDP_PORT):
            raise ValueError("Invalid UDP response")

        return (time.perf_counter() - start) * 1000


def run_test(protocol, count=10):
    results = []

    for i in range(count):
        message = f"Packet {i + 1}".encode()

        try:
            if protocol == "TCP":
                rtt = measure_tcp(message)
            else:
                rtt = measure_udp(message)

            results.append(rtt)

            print(f"[{protocol}] #{i + 1}: {rtt:.3f} ms")

        except (OSError, ValueError) as error:
            results.append(None)

            print(f"[{protocol}] #{i + 1}: Failed - {error}")

        time.sleep(0.1)

    return results


def summarize(results):
    received = [rtt for rtt in results if rtt is not None]

    sent = len(results)
    success = len(received)
    failed = sent - success

    differences = [
        abs(b - a)
        for a, b in zip(results, results[1:])
        if a is not None and b is not None
    ]

    return {
        "sent": sent,
        "received": success,
        "failed": failed,
        "loss": failed / sent * 100 if sent else 0,
        "average": statistics.mean(received) if received else None,
        "minimum": min(received) if received else None,
        "maximum": max(received) if received else None,
        "jitter": statistics.mean(differences) if differences else None
    }


if __name__ == "__main__":
    print("\n--- TCP TEST ---")
    tcp_results = run_test("TCP")

    print("\n--- UDP TEST ---")
    udp_results = run_test("UDP")

    print("\n--- TCP SUMMARY ---")
    print(summarize(tcp_results))

    print("\n--- UDP SUMMARY ---")
    print(summarize(udp_results))
