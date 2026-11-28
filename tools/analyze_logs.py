
import re
import sys
from collections import Counter
from pathlib import Path

DEFAULT_LOG = Path("logs/honeypot.log")


def analyze_log(file_path):
    if not file_path.exists():
        print(f"Error: Log file not found: {file_path}")
        return

    connections = 0
    usernames = Counter()
    source_ips = Counter()
    protocol_errors = 0

    with file_path.open("r", encoding="utf-8") as log:
        for line in log:
            if "incoming connection" in line:
                connections += 1

            if "SSH error:" in line or "did not receive identification string" in line:
                protocol_errors += 1

            if "login attempt for user:" in line:
                username_match = re.search(
                    r"login attempt for user: (.*?) \(password:",
                    line
                )
                ip_match = re.search(r"\[([^:\]]+):\d+ =>", line)

                if username_match:
                    usernames[username_match.group(1)] += 1

                if ip_match:
                    source_ips[ip_match.group(1)] += 1

    print("\n===== SSH HONEYPOT REPORT =====")
    print(f"Log file:             {file_path}")
    print(f"Incoming connections: {connections}")
    print(f"Login attempts:       {sum(usernames.values())}")
    print(f"Protocol errors:      {protocol_errors}")
    print(f"Unique usernames:     {len(usernames)}")
    print(f"Unique source IPs:    {len(source_ips)}")

    print("\nMost targeted usernames:")
    if usernames:
        for username, count in usernames.most_common():
            print(f"  {username}: {count}")
    else:
        print("  No login attempts found.")

    print("\nSource IP activity:")
    if source_ips:
        for ip, count in source_ips.most_common():
            print(f"  {ip}: {count}")
    else:
        print("  No source IPs found.")


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_LOG
    analyze_log(path)
