# Network Connectivity Checker

A Python-based network troubleshooting tool that checks basic network connectivity and DNS resolution on Windows systems.

## Features

- **Gateway Reachability:** Checks connectivity to the default network gateway.
- **Internet Connectivity:** Tests connectivity to a public IP address.
- **DNS Resolution:** Checks whether a domain name can be resolved to an IP address.
- **Packet Loss Calculation:** Calculates packet loss percentage during connectivity tests.
- **Error Handling:** Handles common ping execution errors and DNS resolution failures.
- **Connectivity Report:** Displays all test results in one organized report.

## Technologies Used

- Python 3.8+
- Subprocess
- Socket
- Regular Expressions

## Requirements

- Windows operating system
- Python 3.8 or higher

No external Python packages are required.

## Configuration

You can configure the network targets and packet count in `main.py`:

```python
gateway_ip = "192.168.1.1"
public_ip = "8.8.8.8"
public_website = "google.com"
n_sent_packets = 5
```

Change these values according to your network environment.

## How to Run

1. Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
```

2. Navigate to the project directory:

```bash
cd network-connectivity-checker
```

3. Run the application:

```bash
python main.py
```

## Sample Output

```text
=============================================
NETWORK CONNECTIVITY CHECKER
=============================================

[1] Gateway Connectivity
Status: Reachable
Packets Sent: 5
Packets Received: 5
Packet Loss: 0.0%

[2] Internet Connectivity
Status: Reachable
Packets Sent: 5
Packets Received: 5
Packet Loss: 0.0%

[3] DNS Resolution
Domain: google.com
Status: Successful
Resolved IP: [Resolved IP Address]

=============================================
CHECK COMPLETED
=============================================
```

## Project Structure

```text
network-connectivity-checker/
│
├── main.py
├── README.md
└── .gitignore
```

## Limitations

- Ping output parsing is designed for Windows English-language output.
- DNS resolution uses Python's `socket.gethostbyname()`, which resolves IPv4 addresses.
- ICMP traffic may be blocked by firewalls or network policies.

## Author

Add your name and GitHub profile link here.