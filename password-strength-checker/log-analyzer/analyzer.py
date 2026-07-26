# Simple Log Analyzer
# Project 3

failed_logins = 0
successful_logins = 0

with open("sample.log", "r") as log_file:
    for line in log_file:
        if "FAILED LOGIN" in line:
            failed_logins += 1

        elif "SUCCESSFUL LOGIN" in line:
            successful_logins += 1

print("===== LOG ANALYSIS REPORT =====")
print(f"Failed Login Attempts: {failed_logins}")
print(f"Successful Logins: {successful_logins}")

if failed_logins >= 5:
    print("WARNING: Possible brute-force attack detected!")
else:
    print("No brute-force attack detected.")
