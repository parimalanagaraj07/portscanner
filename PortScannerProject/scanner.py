import socket
from datetime import datetime

target = input("Enter IP address: ")

start_port = int(input("Enter starting port: "))
end_port = int(input("Enter ending port: "))

print(f"\nScanning {target} from port {start_port} to {end_port}...\n")

start_time = datetime.now()

socket.setdefaulttimeout(0.5)

open_ports = []

for port in range(start_port, end_port + 1):

    scanner = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    result = scanner.connect_ex((target, port))

    if result == 0:
        open_ports.append(port)

    scanner.close()

if open_ports:
    print("Open Ports:")
    
    for port in open_ports:
        print(f"Port {port} is OPEN")

else:
    print("No open ports found.")

end_time = datetime.now()

print(f"\nScanning completed in: {end_time - start_time}")
