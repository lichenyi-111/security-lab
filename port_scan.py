import socket
import concurrent.futures

def scan_port(host, port):
    try:
        with socket.create_connection((host, port), timeout=1):
            return port
    except:
        return None

def main():
    host = input("请输入目标IP (例如 127.0.0.1): ").strip()
    start_port = int(input("起始端口 (例如 1): "))
    end_port = int(input("结束端口 (例如 1024): "))

    print(f"\n开始扫描 {host} 端口 {start_port}-{end_port} ...\n")
    open_ports = []

    with concurrent.futures.ThreadPoolExecutor(max_workers=100) as executor:
        futures = {executor.submit(scan_port, host, p): p for p in range(start_port, end_port + 1)}
        for future in concurrent.futures.as_completed(futures):
            port = future.result()
            if port:
                open_ports.append(port)
                print(f"[+] 端口开放: {port}")

    print(f"\n扫描完成，共发现 {len(open_ports)} 个开放端口: {sorted(open_ports)}")

if __name__ == "__main__":
    main()
