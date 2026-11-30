
import subprocess
import socket
import re
from typing import Optional, Tuple


gateway_ip = "192.168.1.1"
public_ip = "8.8.8.8"
public_website = "google.com"
n_sent_packets = 5



def _check_ping(
    target_ip: str,
    n_sent_packets: int
) -> Tuple[bool, Optional[int], Optional[int], Optional[float]]:
    """
    Check network reachability by sending ICMP echo requests.

    Returns:
        Tuple containing:
        - Reachability status
        - Number of packets sent
        - Number of packets received
        - Packet loss percentage
    """
    if n_sent_packets <= 0:
        raise ValueError("Number of packets must be greater than zero.")

    try:
        result = subprocess.run(
            ["ping", "-n", str(n_sent_packets), target_ip],
            capture_output=True,
            text=True,
            check=False,
            timeout=max(10, n_sent_packets * 2)
        )

    except (FileNotFoundError, subprocess.TimeoutExpired, OSError):
        return False, None, None, None

    match = re.search(
        r"Sent = (\d+), Received = (\d+), Lost = (\d+)",
        result.stdout
    )

    if not match:
        return False, None, None, None

    sent_count = int(match.group(1))
    received_count = int(match.group(2))
    lost_count = int(match.group(3))

    packet_loss_percentage = (
        lost_count / sent_count * 100 if sent_count else None
    )

    is_reachable = received_count > 0

    return (
        is_reachable,
        sent_count,
        received_count,
        packet_loss_percentage
    )



def check_gateway_reachability(
    gateway_ip: str,
    n_sent_packets: int = 5
) -> Tuple[bool, Optional[int], Optional[int], Optional[float]]:
    """
    Check whether the default gateway is reachable.
    """
    return _check_ping(gateway_ip, n_sent_packets)


def check_public_ip_reachability(
    public_ip: str,
    n_sent_packets: int = 5
) -> Tuple[bool, Optional[int], Optional[int], Optional[float]]:
    """
    Check internet connectivity by pinging a public IP address.
    """
    return _check_ping(public_ip, n_sent_packets)



def check_dns_resolution(
    domain_name: str
) -> Tuple[bool, Optional[str]]:
    """
    Check whether a domain name can be resolved to an IP address.

    Returns:
        Tuple containing:
        - DNS resolution status
        - Resolved IP address, if successful
    """
    try:
        resolved_ip = socket.gethostbyname(domain_name)
        return True, resolved_ip

    except (socket.gaierror, OSError):
        return False, None


def main() -> None:
    """
    Run all network connectivity checks and display a report.
    """
    print("=" * 45)
    print("NETWORK CONNECTIVITY CHECKER")
    print("=" * 45)

    # Gateway check
    gateway_result = check_gateway_reachability(
        gateway_ip,
        n_sent_packets
    )

    # Public IP check
    public_ip_result = check_public_ip_reachability(
        public_ip,
        n_sent_packets
    )

    # DNS check
    dns_result = check_dns_resolution(public_website)

    print("\n[1] Gateway Connectivity")
    print("Status:", "Reachable" if gateway_result[0] else "Unreachable")
    print("Packets Sent:", gateway_result[1])
    print("Packets Received:", gateway_result[2])
    print("Packet Loss:",f"{gateway_result[3]}%" if gateway_result[3] is not None else "N/A")

    print("\n[2] Internet Connectivity")
    print("Status:", "Reachable" if public_ip_result[0] else "Unreachable")
    print("Packets Sent:", public_ip_result[1])
    print("Packets Received:", public_ip_result[2])
    print("Packet Loss:",f"{public_ip_result[3]}%" if public_ip_result[3] is not None else "N/A")

    print("\n[3] DNS Resolution")
    print("Domain:", public_website)
    print("Status:", "Successful" if dns_result[0] else "Failed")
    print("Resolved IP:", dns_result[1])

    print("\n" + "=" * 45)
    print("CHECK COMPLETED")
    print("=" * 45)


if __name__ == "__main__":
    main()
