
from pathlib import Path
from datetime import datetime

import streamlit as st
import pandas as pd

# Project file locations
PROJECT_ROOT = Path(__file__).resolve().parents[2]

SECURITY_LOG = PROJECT_ROOT / "security" / "logs" / "security.log"
ALERT_LOG = PROJECT_ROOT / "security" / "monitoring" / "alerts.log"

st.set_page_config(
    page_title="NextGen Digital Bank SOC",
    page_icon="🔐",
    layout="wide"
)

st.title("🔐 NextGen Digital Bank")
st.subheader("Security Operations Centre Dashboard")

st.caption("Local defensive security monitoring and analytics")

# Read security logs
def read_logs(file_path):
    if not file_path.exists():
        return []

    with file_path.open("r", encoding="utf-8") as file:
        return file.readlines()


security_events = read_logs(SECURITY_LOG)
alert_events = read_logs(ALERT_LOG)

# Categorize events
failed_auth = [
    event for event in security_events
    if "Authentication failed" in event
]

unauthorized_access = [
    event for event in security_events
    if "Unauthorized account access attempt" in event
]

unauthorized_transfers = [
    event for event in security_events
    if "Unauthorized transfer attempt" in event
]

successful_access = [
    event for event in security_events
    if "Account access granted" in event
]

# Dashboard metrics
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Security Events", len(security_events))
col2.metric("Failed Authentication", len(failed_auth))
col3.metric("Unauthorized Access", len(unauthorized_access))
col4.metric("Active Recorded Alerts", len(alert_events))

st.divider()

# Event overview
st.subheader("Security Event Overview")

event_data = pd.DataFrame({
    "Event Type": [
        "Failed Authentication",
        "Unauthorized Account Access",
        "Unauthorized Transfers",
        "Successful Account Access"
    ],
    "Count": [
        len(failed_auth),
        len(unauthorized_access),
        len(unauthorized_transfers),
        len(successful_access)
    ]
})

st.bar_chart(
    event_data.set_index("Event Type")
)

st.divider()

# Alert monitoring
st.subheader("Security Alerts")

if alert_events:
    for alert in reversed(alert_events[-10:]):
        st.warning(alert.strip())
else:
    st.info("No recorded alerts found.")

# Recent security activity
st.subheader("Recent Security Events")

if security_events:
    recent_events = security_events[-20:]

    st.dataframe(
        pd.DataFrame({
            "Security Event": [
                event.strip() for event in reversed(recent_events)
            ]
        }),
        use_container_width=True,
        hide_index=True
    )
else:
    st.info("No security events recorded yet.")

# Event filtering
st.subheader("Filter Security Events")

event_filter = st.selectbox(
    "Choose an event category",
    [
        "All Events",
        "Authentication Failures",
        "Unauthorized Account Access",
        "Unauthorized Transfers",
        "Successful Account Access"
    ]
)

event_categories = {
    "Authentication Failures": failed_auth,
    "Unauthorized Account Access": unauthorized_access,
    "Unauthorized Transfers": unauthorized_transfers,
    "Successful Account Access": successful_access
}

if event_filter == "All Events":
    filtered_events = security_events
else:
    filtered_events = event_categories[event_filter]

for event in reversed(filtered_events):
    st.text(event.strip())

st.divider()

st.caption(
    "NextGen Digital Bank | Local Security Monitoring Lab | "
    "Demonstration environment only"
)
