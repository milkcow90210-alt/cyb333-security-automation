import socket
import time

ALLOWED_HOSTS = ["127.0.0.1", "scanme.nmap.org"]

def scan_ports(host, start_port, end_port):
    print(f"\nScanning {host} from port {start_port} to {end_port}...\n")

    for port in range(start_port, end_port + 1):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)

        try:
            result = sock.connect_ex((host, port))
            if result == 0:
                print(f"Port {port}: OPEN")
            else:
                print(f"Port {port}: closed")
            time.sleep(0.1)
        except socket.gaierror:
            print("Error: Hostname could not be resolved.")
            break
        except Exception as e:
            print(f"Error scanning port {port}: {e}")
        finally:
            sock.close()

def main():
    host = input("Enter host (127.0.0.1 or scanme.nmap.org): ").strip()

    if host not in ALLOWED_HOSTS:
        print("Error: Only 127.0.0.1 and scanme.nmap.org are allowed for this assignment.")
        return

    try:
        start_port = int(input("Enter starting port: ").strip())
        end_port = int(input("Enter ending port: ").strip())

        if start_port < 1 or end_port > 65535 or start_port > end_port:
            print("Error: Invalid port range.")
            return

        scan_ports(host, start_port, end_port)

    except ValueError:
        print("Error: Ports must be whole numbers.")

if __name__ == "__main__":
    main()