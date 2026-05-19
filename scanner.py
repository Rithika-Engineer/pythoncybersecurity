import socket
import requests
from datetime import datetime

target = input("Enter Target Website: ").strip()

report = []

report.append("===== Vulnerability Scanner Report =====")
report.append(f"Target: {target}")
report.append(f"Scan Time: {datetime.now()}")
report.append("")

# ---------------- PORT SCANNER ----------------

ports = [21, 22, 80, 443, 3306, 8080]

print(f"\nScanning Ports for: {target}\n")

report.append("Open Port Scan Results:")

try:
    for port in ports:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)

        result = s.connect_ex((target, port))

        if result == 0:
            output = f"Port {port} is OPEN"
            print(output)

            report.append(output)

            # Simple risk information
            if port == 21:
                report.append("Risk: FTP port open")
            elif port == 22:
                report.append("Risk: SSH port exposed")
            elif port == 3306:
                report.append("Risk: Database port exposed")

        else:
            print(f"Port {port} is CLOSED")

        s.close()

except socket.gaierror:
    print("Invalid website or IP address")

# ---------------- HEADER SCANNER ----------------

print("\nChecking Security Headers...\n")

report.append("")
report.append("Security Header Results:")

try:
    response = requests.get("https://" + target)

    headers = response.headers

    security_headers = [
        "X-Frame-Options",
        "Content-Security-Policy",
        "Strict-Transport-Security"
    ]

    for header in security_headers:

        if header in headers:
            output = f"{header} is PRESENT"
            print(output)
            report.append(output)

        else:
            output = f"{header} is MISSING"
            print(output)
            report.append(output)

            # Vulnerability information
            if header == "X-Frame-Options":
                report.append("Possible Clickjacking Risk")

            elif header == "Content-Security-Policy":
                report.append("Possible XSS Risk")

            elif header == "Strict-Transport-Security":
                report.append("HTTPS Protection Weak")

    # Server information exposure
    if "Server" in headers:
        server_info = f"Server Information Exposed: {headers['Server']}"
        print(server_info)
        report.append(server_info)

except requests.exceptions.RequestException:
    print("Could not connect to website")

# ---------------- SAVE REPORT ----------------

with open("report.txt", "w") as file:
    for line in report:
        file.write(line + "\n")

print("\nReport saved as report.txt")