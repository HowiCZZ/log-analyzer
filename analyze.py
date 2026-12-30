count = 0
ip_counts = {}

with open("auth.log", encoding="utf-8") as f:
    for line in f:
        if "FAIL" in line:
            count += 1
            ip = line.strip().split("ip=")[1]
            ip_counts[ip] = ip_counts.get(ip, 0) + 1

print("Failed logins:", count)

for ip, n in ip_counts.items():
    print(f"{ip}: {n}")
    if n >= 5:
        print(f"ALERT: {ip} may be brute forcing")
