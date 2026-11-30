import subprocess
import socket
import re
from typing import Optional, Tuple

gateway_ip = "192.168.1.1"
public_ip = "8.8.8.8"
public_website = "google.com"
n_sent_packets = 5


def check_gateway_reachability(
                                gateway_ip: str ,
                                 n_sent_packets = 5
                                 ) -> Tuple[bool, Optional[int], Optional[int], Optional[float]]:

    '''
    Check if the gateway is reachable by pinging it.

    Returns:
        Tuple containing:
        - Reachability status
        - Number of packets sent
        - Number of packets received
        - Packet loss percentage
    '''
    sent_count = n_sent_packets
    result = subprocess.run(["ping", "-n", str(sent_count), gateway_ip],
                            capture_output=True,
                            text=True,
                            check=False)
    if result.returncode == 0:
        match = re.search(
            r"Sent = (\d+), Received = (\d+), Lost = (\d+)",
            result.stdout)
        received_count = None
        packet_loss_percentage = None
        if match and match is not None:
            sent_count = int(match.group(1))
            received_count = int(match.group(2)) 
            n_lost = int(match.group(3))
            packet_loss_percentage = (n_lost / sent_count) * 100 
        return True,sent_count,received_count,packet_loss_percentage
    return False,None,None,None


def check_public_ip_reachability(
                                public_ip: str,
                                n_sent_packets: int = 5
                            ) -> Tuple[bool, Optional[int], Optional[int], Optional[float]]:

    """
    Check internet connectivity by pinging a public IP address.

    Returns:
        Tuple containing:
        - Reachability status
        - Number of packets sent
        - Number of packets received
        - Packet loss percentage
    """
    result = subprocess.run(
        ["ping", "-n", str(n_sent_packets), public_ip],
        capture_output=True,
        text=True,
        check=False
    )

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

def check_dns_resolution(domain_name: str) -> Tuple[bool, Optional[str]]:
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

    except socket.gaierror:
        return False, None
trial = "dsfljnsdknf.com"
is_reachable,n_sent,n_received,perc_loss = check_gateway_reachability(gateway_ip,n_sent_packets)
is_reachable, sent, received, loss = check_public_ip_reachability(public_ip)
is_resolved, resolved_ip = check_dns_resolution(trial)

print("DNS Resolution:", is_resolved)
print("Resolved IP:", resolved_ip)

