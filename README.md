# Vulnerability Scanner Mini Project

## Objective
The objective of this project is to detect basic vulnerabilities in a website or network system by scanning open ports and checking website security headers.

---

## Features
- Scan common open ports
- Detect exposed services
- Check important security headers
- Identify weak security configurations
- Generate a vulnerability report

---

## Technologies Used
- Python
- socket module
- requests module

---

## Ports Scanned
- Port 21  → FTP
- Port 22  → SSH
- Port 80  → HTTP
- Port 443 → HTTPS
- Port 3306 → MySQL
- Port 8080 → Alternate HTTP

---

## Security Headers Checked
- X-Frame-Options
- Content-Security-Policy
- Strict-Transport-Security

---

## Project Workflow
1. User enters target website or IP address
2. Program scans common ports
3. Program checks security headers
4. Vulnerabilities are identified
5. Report is generated and saved

---

## Output
The program generates:
- Port scan results
- Security header analysis
- Vulnerability findings
- report.txt file

---

## Conclusion
This project demonstrates the basics of vulnerability assessment and penetration testing using Python. It helps identify open ports and weak security configurations in websites.

---

## Future Improvements
- Add multi-threading for faster scanning
- Scan more ports
- Add CVE vulnerability database support
- Export reports in PDF format