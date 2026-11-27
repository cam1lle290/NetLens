# NetLens

### TCP & UDP Network Performance Analyzer

A Python-based network performance analysis tool developed for Computer Networks — Assignment No. 4 at Sejong University.

## Overview

NetLens measures and compares TCP and UDP communication using real socket connections. It provides an interactive web dashboard for analyzing round-trip time, response loss, and network delay variation.

The project demonstrates how transport-layer protocols operate in a practical application.

## Features

- TCP and UDP socket communication
- Round Trip Time (RTT) measurement
- Average, minimum, and maximum RTT
- RTT jitter analysis
- Response loss measurement
- Configurable UDP response loss simulation
- Interactive performance visualization
- Dark mode dashboard
- CSV result export
- Protocol verification using Wireshark

## Technologies

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Socket | TCP and UDP communication |
| Streamlit | Web dashboard |
| Pandas | Data processing |
| Statistics | Performance calculations |
| Wireshark | Network packet analysis |
| ChatGPT | AI-assisted development |
| Git & GitHub | Version control and publishing |

## System Architecture

    Streamlit Dashboard (app.py)
                |
        Network Monitor (monitor.py)
                |
        +-------+-------+
        |               |
    TCP Server      UDP Server
    Port 55000      Port 55001

The monitor sends requests to TCP and UDP echo servers, measures response times, validates received data, and calculates performance statistics.

## Project Structure

    NetLens/
    ├── .streamlit/
    │   └── config.toml
    ├── tcp_server.py
    ├── udp_server.py
    ├── client.py
    ├── udp_client.py
    ├── monitor.py
    ├── app.py
    ├── requirements.txt
    ├── .gitignore
    └── README.md

## Installation

Python 3 is required. The project was developed on macOS using Python 3.13.

Create a virtual environment:

    python3 -m venv .venv
    source .venv/bin/activate

Install the dependencies:

    python -m pip install -r requirements.txt

## How to Run

Open three terminal windows in the project directory and activate the virtual environment in each.

Terminal 1 — TCP Server:

    python tcp_server.py

Terminal 2 — UDP Server:

    python udp_server.py

Terminal 3 — Web Dashboard:

    python -m streamlit run app.py

Open http://localhost:8501 in a web browser.

Select the number of requests and click **Start Network Test**.

## UDP Response Loss Simulation

To simulate missing UDP responses, stop the UDP server and restart it using:

    python udp_server.py --drop-every 5

The server intentionally skips every fifth response. With 20 requests, the expected response loss is 20%.

To restore normal operation:

    python udp_server.py

This experiment simulates missing application responses rather than actual network-layer packet loss.

## Experimental Results

### Experiment 1 — Normal Communication

| Metric | TCP | UDP |
|---|---:|---:|
| Requests | 20 | 20 |
| Successful responses | 20 | 20 |
| Response loss | 0% | 0% |
| Average RTT | 1.196 ms | 3.688 ms |
| Minimum RTT | 0.232 ms | 1.664 ms |
| Maximum RTT | 10.811 ms | 11.640 ms |
| RTT jitter | 0.813 ms | 2.314 ms |

### Experiment 2 — UDP Response Loss Simulation

| Metric | TCP | UDP |
|---|---:|---:|
| Requests | 20 | 20 |
| Successful responses | 20 | 16 |
| Failed requests | 0 | 4 |
| Response loss | 0% | 20% |

Both experiments were conducted using the local loopback interface.

## Wireshark Verification

Wireshark was used to capture and inspect network traffic on the macOS loopback interface (lo0).

Display filter:

    tcp.port == 55000 || udp.port == 55001

The captured traffic demonstrated:

- TCP three-way handshake: SYN, SYN-ACK, ACK
- TCP sequence and acknowledgment numbers
- TCP connection termination
- UDP connectionless communication
- Missing UDP responses during the simulated loss experiment

The relevant capture contained 240 TCP packets and 36 UDP datagrams, including 20 UDP requests and 16 UDP responses.

## AI-Assisted Development

ChatGPT was used as an AI development partner throughout the project.

The development process included:

- Project planning and system architecture
- TCP and UDP socket implementation
- Code explanation and debugging
- Network measurement implementation
- Dashboard development
- Response loss simulation
- Wireshark analysis
- Documentation

The application was implemented, executed, tested, and debugged locally through an iterative human-AI collaboration process.

## Limitations

- The current implementation measures localhost communication, not internet connection speed.
- TCP RTT measurements exclude connection establishment time.
- Response loss does not necessarily indicate physical network packet loss.
- RTT jitter is calculated using the average absolute difference between consecutive successful measurements.
- Performance results depend on system load and execution conditions.

## Future Improvements

- Remote server monitoring
- Continuous real-time measurements
- Throughput measurement
- Network performance alerts
- AI-powered network diagnostics

## Conclusion

NetLens demonstrates the practical implementation of TCP and UDP through real network communication, performance measurement, and packet analysis.

This project connects computer networking theory with practical software development.

## Author

Computer Science Student  
Sejong University  
Computer Networks — Assignment No. 4  
November 2026