import nmap
import os
from config import OUTPUT_DIR, COMMON_PORTS

nm = nmap.PortScanner()

def scan_host(host):
    """Scan single host for ports/services/OS."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    xml_out = f"{OUTPUT_DIR}/{host}.xml"
    
    # CORRECT API: 'arguments=', not 'args='
    nm.scan(host, COMMON_PORTS, arguments='-sV -sC -T4 --open -Pn') 
    
    if host in nm.all_hosts():
        # 2. OPTIONAL: If you want to save the XML file manually
        xml_out = f"{OUTPUT_DIR}/{host}.xml"
        with open(xml_out, "wb") as f:
            f.write(nm.get_nmap_last_output())
            
        return nm[host]
        
    print(f"No hosts found for {host}")
    return {}

def get_open_ports(host_data):
    """Extract open ports/services."""
    ports = {}
    if 'tcp' in host_data:
        for port, data in host_data['tcp'].items():
            ports[int(port)] = data.get('name', 'unknown')
    return ports