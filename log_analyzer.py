from collections import Counter
import re

LOG_FILE = "sample_log.txt"


def read_log_file(filename):
    with open(filename, "r") as file:
        return file.readlines()


def extract_ips(lines):
    ip_pattern = r"\b(?:\d{1,3}\.){3}\d{1,3}\b"
    ips = []

    for line in lines:
        matches = re.findall(ip_pattern, line)
        ips.extend(matches)

    return ips


def count_failed_logins(lines):
    count = 0
    for line in lines:
        if "Failed login attempt" in line:
            count += 1
    return count


def count_errors(lines):
    count = 0
    for line in lines:
        if "ERROR" in line:
            count += 1
    return count


def main():
    lines = read_log_file(LOG_FILE)

    failed_logins = count_failed_logins(lines)
    errors = count_errors(lines)
    ip_counts = Counter(extract_ips(lines))

    print("\n=== Log Analysis Results ===")
    print(f"Failed Login Attempts: {failed_logins}")
    print(f"Error Events: {errors}")

    print("\nTop IP Addresses:")
    for ip, count in ip_counts.most_common(5):
        print(f"{ip} → {count} times")


if __name__ == "__main__":
    main()