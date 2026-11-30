![Network Connectivity Checker](assets/repository-banner.png)

# Network Connectivity Checker

A lightweight Python-based network troubleshooting tool for checking gateway reachability, internet connectivity, packet loss, and DNS resolution on Windows.

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white" alt="Python 3.8+">
  <img src="https://img.shields.io/badge/Platform-Windows-0078D6?logo=windows&logoColor=white" alt="Windows">
  <img src="https://img.shields.io/badge/Dependencies-None-brightgreen" alt="No external dependencies">
  <img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="MIT License">
</p>

## Overview

Network Connectivity Checker is a command-line tool designed to perform basic network diagnostics and help identify common connectivity issues.

It runs three checks and displays their results in a single, organized report.

## Features

- **Gateway Reachability:** Tests connectivity to the local network gateway using ICMP ping.
- **Internet Connectivity:** Checks reachability of a public IP address.
- **DNS Resolution:** Resolves a domain name to its IPv4 address.
- **Packet Loss Calculation:** Calculates packet loss percentage from ping statistics.
- **Error Handling:** Handles common ping execution errors, timeouts, and DNS resolution failures.
- **Connectivity Report:** Displays the results of all checks in one report.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Subprocess | Execute Windows ping commands |
| Socket | DNS resolution |
| Regular Expressions | Parse ping statistics |
| Git & GitHub | Version control and project hosting |

## Architecture

The following diagram illustrates the application's execution workflow:

```mermaid
flowchart TD
    A([Start]) --> B[Main Workflow]

    B --> C[Gateway Reachability Check]
    B --> D[Public IP Reachability Check]
    B --> E[DNS Resolution Check]

    C --> F[Collect Gateway Results]
    D --> G[Collect Internet Results]
    E --> H[Collect DNS Results]

    F --> I[Generate Connectivity Report]
    G --> I
    H --> I

    I --> J([End])

    classDef process fill:#153B65,stroke:#3B82F6,color:#FFFFFF
    classDef terminal fill:#166534,stroke:#22C55E,color:#FFFFFF

    class B,C,D,E,F,G,H,I process
    class A,J terminal
```

## Application Preview

The application displays a summary of the connectivity tests in the terminal.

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

> The output above is an example. Actual results depend on the network environment.

## Requirements

- Windows operating system
- Python 3.8 or higher

No external Python packages are required.

## Configuration

Update the configuration variables in `main.py` to match your network environment:

```python
gateway_ip = "192.168.1.1"
public_ip = "8.8.8.8"
public_website = "google.com"
n_sent_packets = 5
```

## Installation & Usage

**1. Clone the repository**

```bash
git clone https://github.com/ahmedshahin12347/network-connectivity-checker
```

**2. Navigate to the project directory**

```bash
cd network-connectivity-checker
```

**3. Run the application**

```bash
python main.py
```
![Application Output](screenshots/network-report.png)
## Project Structure

```text
network-connectivity-checker/
│
├── assets/
│   └── repository-banner.png
│
├── screenshots/
│   └── network-report.png
│
├── main.py
├── README.md
├── LICENSE
└── .gitignore
```

## Limitations

- Ping statistics parsing is designed for English-language Windows output.
- DNS resolution uses `socket.gethostbyname()`, which resolves IPv4 addresses.
- ICMP traffic may be blocked by firewalls or network policies.
- The configured gateway IP should match the gateway address used by the local network.

## Future Improvements

- Add support for Linux and macOS.
- Export diagnostic reports to CSV or text files.
- Add configurable timeout and retry options.
- Improve command-line arguments and configuration handling.
- Add automated unit tests.

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## Author

**Ahmed Shahin**

[GitHub Profile](https://github.com/ahmedshahin12347)