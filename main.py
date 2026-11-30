import subprocess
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

is_reachable,n_sent,n_received,perc_loss = check_gateway_reachability(gateway_ip,n_sent_packets)

