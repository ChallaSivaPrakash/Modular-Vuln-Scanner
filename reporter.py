import json
import os
from datetime import datetime
from config import OUTPUT_DIR
import openpyxl
from openpyxl.styles import Font, PatternFill

def generate_report(host, ports, vulns, host_data, banners):
    
    """Generates JSON and Excel reports."""
    timestamp = datetime.now().isoformat()
    
    """JSON + Excel report."""
    report = {
        'scan_date': timestamp,
        'host': host,
        'os': host_data.get('osmatch', 'Unknown'),
        'open_ports': ports,
        'banners': banners,
        'potential_vulns': vulns
    }
    json_path = os.path.join(OUTPUT_DIR, f"{host}_report.json")
    with open(json_path, 'w') as f:
        json.dump(report, f, indent=2)
        
    # 2. GENERATE EXCEL
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Security Scan Results"
    
    # Setup Headers
    headers = ["Port", "Service", "Banner", "Vulnerability Note"]
    ws.append(headers)
    
    # Style Headers (Bold + Gray Background)
    header_font = Font(bold=True, color="FFFFFF")
    header_fill = PatternFill(start_color="4F4F4F", end_color="4F4F4F", fill_type="solid")
    for cell in ws["1:1"]:
        cell.font = header_font
        cell.fill = header_fill

    # Add Data
    for port, service in ports.items():
        banner = banners.get(port, "N/A")
        # Find if this port has a specific vuln mentioned
        port_vuln = "None detected"
        for v in vulns:
            if str(port) in v:
                port_vuln = v
        
        ws.append([port, service, banner, port_vuln])
    
    # Save Excel file
    excel_path = os.path.join(OUTPUT_DIR, f"{host}_report.xlsx")
    wb.save(excel_path)
    
    print(f"\n[+] Reports Generated Successfully:")
    print(f"    - JSON: {json_path}")
    print(f"    - EXCEL: {excel_path}")
    
    # print(f"JSON report: {report_path}")
    # print(json.dumps(report, indent=2))