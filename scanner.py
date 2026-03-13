import requests
import socket

print("Simple Bug Bounty Scanner")

url = input("Enter website URL: ")

# Check HTTP Response
try:
    response = requests.get(url)
    print("Website Status Code:", response.status_code)
except:
    print("Website unreachable")

# Check Security Headers
headers = response.headers

security_headers = [
    "X-Frame-Options",
    "X-XSS-Protection",
    "Content-Security-Policy"
]

print("\nChecking Security Headers...\n")

for header in security_headers:
    if header in headers:
        print(header, "is present")
    else:
        print(header, "is missing (Possible vulnerability)")

# Simple Port Scan
host = url.replace("https://","").replace("http://","")

print("\nScanning Ports...\n")

ports = [21,22,80,443]

for port in ports:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)
    result = s.connect_ex((host, port))

    if result == 0:
        print("Port",port,"is OPEN")
    else:
        print("Port",port,"is CLOSED")

    s.close()