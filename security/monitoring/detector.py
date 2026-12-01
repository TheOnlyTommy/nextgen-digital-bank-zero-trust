from pathlib import Path
from datetime import datetime
from collections import Counter

# Resolve project paths automatically
PROJECT_ROOT = Path(__file__).resolve().parents[2]

LOG_FILE = PROJECT_ROOT / "security" / "logs" / "security.log"
ALERT_FILE = PROJECT_ROOT / "security" / "monitoring" / "alerts.log"


def detect_threats():
    if not LOG_FILE.exists():
        print("Security log file not found.")
        return

    with LOG_FILE.open("r", encoding="utf-8") as file:
        logs = file.readlines()

    failed_authentication = [
        line for line in logs
        if "Authentication failed" in line
    ]

    unauthorized_access = [
        line for line in logs
        if "Unauthorized account access attempt" in line
    ]

    unauthorized_transfers = [
        line for line in logs
        if "Unauthorized transfer attempt" in line
    ]

    alerts = []

    if len(failed_authentication) >= 3:
        alerts.append(
            f"WARNING: {len(failed_authentication)} failed "
            "authentication events detected."
        )

    if unauthorized_access:
        alerts.append(
            f"WARNING: {len(unauthorized_access)} unauthorized "
            "account access event(s) detected."
        )

    if unauthorized_transfers:
        alerts.append(
            f"WARNING: {len(unauthorized_transfers)} unauthorized "
            "transfer event(s) detected."
        )

    timestamp = datetime.now().astimezone().isoformat(
        timespec="seconds"
    )

    if alerts:
        with ALERT_FILE.open("a", encoding="utf-8") as file:
            for alert in alerts:
                file.write(f"{timestamp} | {alert}\n")
                print(alert)
    else:
        print("Monitoring complete: no configured alert conditions met.")


if __name__ == "__main__":
    detect_threats()