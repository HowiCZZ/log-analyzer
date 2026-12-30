count = 0
ip_counts = {}

with open("auth.log", encoding="utf-8") as f:
    for line in f:
        if "FAIL" in line:
            count += 1
            ip = line.strip().split("ip=")[1]
            ip_counts[ip] = ip_counts.get(ip, 0) + 1

with open("report.txt", "w", encoding="utf-8") as report:
    report.write(f"Failed logins: {count}\n")

    for ip, n in ip_counts.items():
        report.write(f"{ip}: {n}\n")
        if n >= 5:
            report.write(f"ALERT: {ip} may be brute forcing\n")

print("Report saved to report.txt")