import socket
from datetime import datetime

def scan_port(target, port):
    try:
        scanner = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        scanner.settimeout(1)

        result = scanner.connect_ex((target, port))

        if result == 0:
            status = "OPEN"
        else:
            status = "CLOSED"

        scanner.close()
        return status

    except socket.gaierror:
        return "HOSTNAME ERROR"
    except socket.error:
        return "CONNECTION ERROR"


def main():
    target = input("Enter target IP address or hostname: ")

    common_ports = {
        21: "FTP",
        22: "SSH",
        23: "Telnet",
        25: "SMTP",
        53: "DNS",
        80: "HTTP",
        110: "POP3",
        139: "NetBIOS",
        143: "IMAP",
        443: "HTTPS",
        445: "SMB",
        3306: "MySQL",
        8080: "HTTP Alternate"
    }

    scan_time = datetime.now()
    open_ports = []

    report = []
    report.append("PYTHON PORT SCANNER REPORT")
    report.append("-" * 50)
    report.append(f"Target: {target}")
    report.append(f"Scan Time: {scan_time}")
    report.append("-" * 50)

    print("-" * 50)
    print(f"Scanning target: {target}")
    print(f"Scan started at: {scan_time}")
    print("-" * 50)

    for port, service in common_ports.items():
        status = scan_port(target, port)
        result_line = f"Port {port} ({service}): {status}"

        print(result_line)
        report.append(result_line)

        if status == "OPEN":
            open_ports.append((port, service))

    report.append("-" * 50)
    report.append("OPEN PORTS SUMMARY")

    print("-" * 50)
    print("OPEN PORTS SUMMARY")

    if open_ports:
        for port, service in open_ports:
            summary_line = f"Port {port} ({service}) is OPEN"
            print(summary_line)
            report.append(summary_line)
    else:
        print("No open ports found.")
        report.append("No open ports found.")

    report.append("-" * 50)
    report.append("Scan completed.")

    with open("scan_report.txt", "w") as file:
        for line in report:
            file.write(line + "\n")

    print("-" * 50)
    print("Scan completed.")
    print("Report saved as scan_report.txt")


if __name__ == "__main__":
    main()