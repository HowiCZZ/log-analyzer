count = 0

with open("auth.log", encoding="utf-8") as f:
    for line in f:
        if "FAIL" in line:
            print(line.strip())
            count += 1

print("Failed logins:", count)
