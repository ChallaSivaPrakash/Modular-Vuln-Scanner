import sys
from config import OUTPUT_DIR, TARGETS, COMMON_PORTS
from scanner import scan_host, get_open_ports
from banner_grabber import get_banners  
from vuln_checker import check_vulns
from reporter import generate_report

# Terminal Colors
RED = '\033[91m'
GREEN = '\033[92m'
YELLOW = '\033[93m'
RESET = '\033[0m'

def main():
    target = None
    
    # CLI arg first
    if len(sys.argv) > 1:
        target = sys.argv[1]
        print(f"CLI target: {target}")
    else:
        target = input(f"{YELLOW}Enter target IP/hostname (Enter=scanme.nmap.org): {RESET} ").strip()
        if not target:
            target = TARGETS[0]
    
    print(f"\n{GREEN}[*] Initializing Drone Scan on {target}...{RESET}")
    host_data = scan_host(target)
    
    if not host_data:
        print(f"{RED}[!] Scan failed. Target might be down or blocking pings (Try adding -Pn to Nmap args).{RESET}")
        return
    
    ports = get_open_ports(host_data)
    
    # NEW STEP: Grab Banners
    print(f"{GREEN}[*] Extracting service banners...{RESET}")
    banners = get_banners(target, ports)
    
    # Pass banners to the checker and reporter
    print(f"{GREEN}[*] Running Heuristic Vulnerability Checks...{RESET}")
    vulns = check_vulns(host_data, ports, banners)
    
    for v in vulns:
        if "No common vulns" not in v:
            print(f"    {RED}-> WARNING: {v}{RESET}")
            
    generate_report(target, ports, vulns, host_data, banners)
    
    print("-" * 50)
    print(f"{GREEN}Mission Complete.{RESET}")

if __name__ == "__main__":
    main()