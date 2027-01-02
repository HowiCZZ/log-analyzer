from datetime import datetime, timedelta

times_by_ip = {}

def is_burst(times):
    times = sorted(times)
    for i in range(len(times) - 4):
        if times[i + 4] - times[i] <= timedelta(minutes=5):
            return True
    return False

count = 0
ip_counts = {}

with open("auth.log", encoding="utf-8") as f:
    for line in f:
        if "FAIL" in line:
            count += 1
            ip = line.strip().split("ip=")[1]
            when = datetime.strptime(line[:19], "%Y-%m-%d %H:%M:%S")
            times_by_ip.setdefault(ip, []).append(when)
            ip_counts[ip] = ip_counts.get(ip, 0) + 1

with open("report.txt", "w", encoding="utf-8") as report:
    report.write(f"Failed logins: {count}\n")

    for ip, n in ip_counts.items():
        report.write(f"{ip}: {n}\n")
        if is_burst(times_by_ip[ip]):
            report.write(f"ALERT: {ip} may be brute forcing\n")

print("Report saved to report.txt")