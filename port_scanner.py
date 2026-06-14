import socket

open_port=0

target = input("Enter IP address: ")

print(f"\nScanning {target}...\n")

start_port = int(input("Enter start port: "))
end_port = int(input("Enter end port: "))

for port in range(start_port,end_port+1):
    print(f"Checking port {port}")

    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)

    result = s.connect_ex((target, port))

    if result == 0:
        print(f"Port {port} is OPEN")
        open_port+=1
       

s.close()
print(f"\nTotal Open Ports: {open_port}")

print("\nScan completed!")