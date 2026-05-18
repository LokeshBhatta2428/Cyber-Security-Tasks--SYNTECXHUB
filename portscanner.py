import socket
import threading

def scan_port(host, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)
    
    try:
        result = s.connect_ex((host, port))
        
        if result == 0:
            print(f"[OPEN] Port {port}")
        else:
            print(f"[CLOSED] Port {port}")
    
    except socket.timeout:
        print(f"[TIMEOUT] Port {port}")
    
    except socket.gaierror:
        print("Hostname could not be resolved")
    
    except Exception as e:
        print(f"[ERROR] Port {port}: {e}")
    
    finally:
        s.close()


def threaded_scan(host, start_port, end_port):
    threads = []
    
    for port in range(start_port, end_port + 1):
        t = threading.Thread(target=scan_port, args=(host, port))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()


def main():
    host = input("Enter target host (IP or domain): ")
    start_port = int(input("Start port: "))
    end_port = int(input("End port: "))
    
    print(f"\nScanning {host} from port {start_port} to {end_port}...\n")
    
    threaded_scan(host, start_port, end_port)


if __name__ == "__main__":
    main()