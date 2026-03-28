# 🎯 AutoRecon Vulnerability Scanner

A modular Python reconnaissance tool that automates network scanning, service enumeration, banner grabbing, and heuristic vulnerability flagging. 

Designed to replace manual Nmap commands with an automated pipeline, this tool generates structured JSON logs and client-ready Excel reports for penetration testers and SOC analysts.

## ✨ Key Features

* **Automated Reconnaissance:** Utilizes Nmap (`-sV -sC -T4 --open -Pn`) for fast, stealthy port and OS discovery.
* **Intelligent Banner Grabbing:** Uses custom socket and HTTP request implementations to extract server headers and hidden version numbers.
* **Heuristic Vulnerability Engine:** Cross-references open ports and exact service banners against a customizable database of known risks (e.g., CVE-2021-41773, MS17-010).
* **Professional Reporting:** Automatically parses complex terminal data into human-readable `.xlsx` spreadsheets and machine-readable `.json` files.
* **Modular Architecture:** Built with decoupled Python scripts (`scanner.py`, `vuln_checker.py`, `reporter.py`) making it easy to scale and add new vulnerability rules.

## 🛠️ Project Architecture
* **`config.py`**: Centralized configuration for target scopes and I/O directories.
* **`scanner.py`**: The Nmap wrapper that handles raw network probing.
* **`banner_grabber.py`**: Extracts precise software versions from open ports.
* **`vuln_checker.py`**: The logic engine that flags critical CVEs based on gathered data.
* **`reporter.py`**: Formats and exports the final data.

## 🚀 Installation (macOS/Linux)

**1. Install System Dependencies (Nmap)**
```bash
brew install nmap  # macOS
# OR
sudo apt install nmap # Linux