import requests
import socket
import urllib3

# Suppress warnings for sites without proper SSL certificates (common in testing)
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def grab_web_banner(ip, port):
    """Attempt to read the 'Server' header from an HTTP/HTTPS port."""
    try:
        url = f"http://{ip}:{port}"
        if port in [443, 8443]:
            url = f"https://{ip}:{port}"
            
        # We use a 3-second timeout so the script doesn't hang forever
        response = requests.get(url, timeout=3, verify=False) 
        return response.headers.get('Server', 'Hidden/Unknown Web Server')
    except Exception:
        return None

def grab_raw_banner(ip, port):
    """Attempt to read a raw text banner from non-web ports (like FTP or SSH)."""
    try:
        s = socket.socket()
        s.settimeout(2)
        s.connect((ip, int(port)))
        # Send a blank request to trigger a response
        s.send(b"HEAD / HTTP/1.0\r\n\r\n") 
        banner = s.recv(1024).decode('utf-8', errors='ignore').strip()
        s.close()
        
        if banner:
            # Return just the first line of the response
            return banner.split('\n')[0][:50] 
        return None
    except Exception:
        return None

def get_banners(ip, ports_dict):
    """Master function to get banners for all open ports."""
    banners = {}
    for port, service in ports_dict.items():
        banner = None
        # If Nmap thinks it's a web server, use the web grabber
        if 'http' in service.lower() or port in [80, 443, 8080]:
            banner = grab_web_banner(ip, port)
        # Otherwise, try the raw grabber
        else:
            banner = grab_raw_banner(ip, port)
            
        banners[port] = banner if banner else "No banner grabbed"
        
    return banners