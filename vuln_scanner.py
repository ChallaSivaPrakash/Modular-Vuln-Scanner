# nmap_scanner.py - Run in Kali/Python morning
import nmap  # pip install python-nmap

scanner = nmap.PortScanner()
target = 'scanme.nmap.org'  # Test site
scanner.scan(target, '1-1000')

for host in scanner.all_hosts():
    print(f"Host: {host} ({scanner[host].hostname()})")
    for proto in scanner[host].all_protocols():
        ports = scanner[host][proto].keys()
        for port in sorted(ports):
            state = scanner[host][proto][port]['state']
            print(f"Port {port}: {state}")