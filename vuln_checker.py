def check_vulns(host_data, ports, banners):
    """Basic vuln flags based on services and exact banners."""
    vulns = []
    
    for port, service in ports.items():
        banner = banners.get(port, "").lower()
        
        # Check if the banner reveals an exact, potentially old version
        if "apache/2.4.49" in banner:
            vulns.append(f"CRITICAL: Apache 2.4.49 on port {port} is vulnerable to Path Traversal (CVE-2021-41773)")
        
        if service == 'http' and port == 80:
            vulns.append(f"HTTP on {port}: Check for dir traversal/XSS")
            
        elif 'microsoft' in str(host_data).lower():
            vulns.append(f"MS {service} on {port}: EternalBlue? (MS17-010)")
            
        elif service.startswith('ssl') or service == 'https':
            vulns.append(f"TLS/SSL on {port}: Test Heartbleed/POODLE")
            
        elif service == 'smb' and port == 445:
            vulns.append("SMBv1? Run enum4linux for EternalBlue")
            
    return vulns if vulns else ["No common vulns detected"]