import os

OUTPUT_DIR = os.path.join(os.path.expanduser("~"), "Desktop", "pentest-projects", "reports")
os.makedirs(OUTPUT_DIR, exist_ok=True)

NMAP_PATH = "/opt/homebrew/bin/nmap"  # Run `which nmap` to confirm
COMMON_PORTS = "22,21,80,443,8080,3000,5000,5432,3306"
TARGETS = ["scanme.nmap.org"]  # Safe test target
VULN_SOURCES = ["https://cve.mitre.org/data/refs/refmap/source-NVD.json"]