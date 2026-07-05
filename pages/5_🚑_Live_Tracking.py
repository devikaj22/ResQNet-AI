import streamlit as st
import time

st.title("🚑 Live Emergency Tracking System")

if st.button("Start Tracking Incident"):

    steps = [
        "🔍 Accident Verified by AI",
        "🚗 Vehicle Number Detected",
        "👤 Victim Identified from Database",
        "📍 Locating Nearby Hospitals",
        "🏥 Hospital Notification Sent",
        "🚑 Ambulance Dispatched",
        "👨‍👩‍👧 Family Notified",
        "🚔 Police Station Alerted",
        "✅ Incident Closed"
    ]

    progress = st.progress(0)
    status = st.empty()

    for i, step in enumerate(steps):
        status.info(step)
        time.sleep(1)
        progress.progress((i + 1) / len(steps))

    st.success("🎉 Emergency Case Handled Successfully!")