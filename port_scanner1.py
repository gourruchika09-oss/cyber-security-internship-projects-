import socket
from concurrent.futures import ThreadPoolExecutor

# Purane results clear karega
open("scan_results.txt", "w").close()

# User input
target = input("Enter target IP or domain: ")
start_port = int(input("Start port: "))
end_port = int(input("End port: "))


def scan_port(port):
    try:
        # TCP socket
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)

        # Port check
        result = sock.connect_ex((target, port))

        if result == 0:
            output = f"[OPEN] Port {port}"
        else:
            output = f"[CLOSED] Port {port}"

        print(output)

        # File me save
        with open("scan_results.txt", "a") as file:
            file.write(output + "\n")

        sock.close()

    except socket.timeout:
        output = f"[TIMEOUT] Port {port}"
        print(output)

        with open("scan_results.txt", "a") as file:
            file.write(output + "\n")

    except Exception as e:
        print(f"Error on port {port}: {e}")


print(f"\nScanning {target}...\n")

# Multithreading
with ThreadPoolExecutor(max_workers=50) as executor:
    for port in range(start_port, end_port + 1):
        executor.submit(scan_port, port)

print("\nScan completed.")
input("Press Enter to exit...")