# Log Analyzer
A Python script that finds possible brute force attacks in a login log.

## How to run
```
python analyze.py
```
It reads `auth.log` and saves the results to `report.txt`.

## Example report
```
Failed logins: 6
203.0.113.5: 5
ALERT: 203.0.113.5 may be brute forcing
192.0.2.10: 1
```

## Limitations
- The data in `auth.log` is fake, for practice only.
- It alerts only when one IP fails 5 times within 5 minutes, so slower attacks are missed.

## What I learned
- Read `auth.log` line by line with UTF-8 encoding, filter `"FAIL"` entries, and extract source IPs using string splitting.
- Counted failed logins per IP with a dictionary (`dict.get(ip, 0) + 1`), and flagged an IP only when it had 5 failures within 5 minutes, using `datetime` and `timedelta`.
- Wrote formatted summaries and alerts to `report.txt` using `with open(..., "w")`.
- Practiced branching off `main` (`add-alert`, `save-report`), verifying output before committing, and resolving merge conflicts without leaving conflict markers.
- Learned that attackers can avoid this rule by going slowly or using many IP addresses.
