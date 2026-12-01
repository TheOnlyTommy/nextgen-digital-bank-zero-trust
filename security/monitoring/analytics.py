
from pathlib import Path
from datetime import datetime, timedelta
from collections import Counter

PROJECT_ROOT = Path(__file__).resolve().parents[2]

LOG_FILE = PROJECT_ROOT / "security" / "logs" / "security.log"
ALERT_FILE = PROJECT_ROOT / "security" / "monitoring" / "alerts.log"

WINDOW_MINUTES = 10


def read_recent_events():
    if not LOG_FILE.exists():
        return []

    cutoff = datetime.now() - timedelta(minutes=WINDOW_MINUTES)
    recent_events = []

    with LOG_FILE.open("r", encoding="utf-8") as file:
        for line in file:
            try:
                timestamp = datetime.strptime(
                    line[:19],
                    "%Y-%m-%d %H:%M:%S"
                )

                if timestamp >= cutoff:
                    recent_events.append(line.strip())

            except ValueError:
                continue

    return recent_events


def analyze_events(events):
    categories = Counter()

    for event in events:
        if "Authentication failed" in event:
            categories["failed_authentication"] += 1

        elif "Unauthorized account access attempt" in event:
            categories["unauthorized_access"] += 1

        elif "Unauthorized transfer attempt" in event:
            categories["unauthorized_transfer"] += 1

        elif "Account access granted" in event:
            categories["successful_access"] += 1

    return categories


def generate_alerts(categories):
    alerts = []

    failed = categories["failed_authentication"]
    unauthorized = categories["unauthorized_access"]
    transfers = categories["unauthorized_transfer"]

    if failed >= 3:
        alerts.append({
            "severity": "HIGH",
            "event": "Repeated authentication failures",
            "count": failed
        })

    elif failed >= 2:
        alerts.append({
            "severity": "MEDIUM",
            "event": "Multiple authentication failures",
            "count": failed
        })

    if unauthorized >= 1:
        alerts.append({
            "severity": "HIGH",
            "event": "Unauthorized account access",
            "count": unauthorized
        })

    if transfers >= 1:
        alerts.append({
            "severity": "CRITICAL",
            "event": "Unauthorized transfer attempt",
            "count": transfers
        })

    return alerts


def save_alerts(alerts):
    timestamp = datetime.now().astimezone().isoformat(
        timespec="seconds"
    )

    with ALERT_FILE.open("a", encoding="utf-8") as file:
        for alert in alerts:
            message = (
                f"{timestamp} | "
                f"{alert['severity']} | "
                f"{alert['event']} | "
                f"Events: {alert['count']}"
            )

            file.write(message + "\n")


def main():
    print("\nNEXTGEN DIGITAL BANK")
    print("ADVANCED SECURITY ANALYTICS")
    print("-" * 40)

    events = read_recent_events()
    categories = analyze_events(events)
    alerts = generate_alerts(categories)

    print(f"Analysis window: {WINDOW_MINUTES} minutes")
    print(f"Recent events: {len(events)}")

    print("\nEVENT SUMMARY")

    for category, count in categories.items():
        print(f"{category}: {count}")

    print("\nSECURITY ALERTS")

    if alerts:
        for alert in alerts:
            print(
                f"[{alert['severity']}] "
                f"{alert['event']} "
                f"(Count: {alert['count']})"
            )

        save_alerts(alerts)

        print("\nAlerts successfully recorded.")

    else:
        print("No configured alert conditions detected.")

    print("\nAnalysis completed.")


if __name__ == "__main__":
    main()
