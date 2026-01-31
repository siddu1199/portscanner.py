import socket
from datetime import datetime

def get_service_name(port):
    try:
        return socket.getservbyport(port)
    except:
        return "Unknown"

target = input("Enter target IP or hostname: ")

print("\n" + "=" * 50)
print(f"Starting Port Scan on {target}")
print(f"Scan Time: {datetime.now()}")
print("=" * 50 + "\n")

start_port = int(input("Enter start port: "))
end_port = int(input("Enter end port: "))

open_ports = []

for port in range(start_port, end_port + 1):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)

    if s.connect_ex((target, port)) == 0:
        service = get_service_name(port)
        result = f"Port {port} OPEN ({service})"
        print("[+] " + result)
        open_ports.append(result)

    s.close()

with open("open_ports.txt", "w") as file:
    for entry in open_ports:
        file.write(entry + "\n")

print("\n" + "=" * 50)
print(f"Scan completed. {len(open_ports)} open ports found.")
print("Results saved to open_ports.txt")
print("=" * 50)

