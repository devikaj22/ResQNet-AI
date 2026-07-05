import streamlit as st
import requests
import time

st.title("📸 Report Accident (AI Powered)")

# Input fields
uploaded_file = st.file_uploader("Upload Accident Image", type=["jpg", "jpeg", "png"])
location = st.text_input("Enter Location")

# Your CrewAI API details (you will paste yours here)
API_BASE = "https://road-accident-emergency-response-system-v1--1a70a204.crewai.com"   # <-- replace this
TOKEN = "b61210dd928c"            # <-- replace this

headers = {
    "Authorization": f"Bearer {TOKEN}",
    "Content-Type": "application/json"
}

if st.button("Submit Accident Report"):

    if uploaded_file and location:

        st.success("Accident Submitted to AI System 🚀")

        # STEP 1: Get required inputs (optional but good for demo)
        try:
            inputs_res = requests.get(
                f"{API_BASE}/inputs",
                headers=headers
            )
        except:
            st.warning("Could not fetch inputs metadata")

        # STEP 2: Start CrewAI execution
        payload = {
            "location": location,
            "image": "uploaded_image_placeholder"
        }

        kickoff_res = requests.post(
            f"{API_BASE}/kickoff",
            headers=headers,
            json=payload
        )

        if kickoff_res.status_code == 200:

            kickoff_data = kickoff_res.json()
            kickoff_id = kickoff_data.get("kickoff_id") or kickoff_data.get("id")

            st.info(f"AI Processing Started... ID: {kickoff_id}")

            progress = st.progress(0)
            status_box = st.empty()

            # STEP 3: Poll status
            for i in range(10):

                time.sleep(2)

                status_res = requests.get(
                    f"{API_BASE}/status/{kickoff_id}",
                    headers=headers
                )

                if status_res.status_code == 200:
                    data = status_res.json()

                    status_box.write("🔄 AI Processing...")

                    progress.progress((i + 1) / 10)

                    # If completed
                    if data.get("status") == "completed":
                        st.success("🚑 Emergency Process Completed")

                        st.json(data)  # show full AI result

                        break

        else:
            st.error("Failed to start CrewAI workflow")

    else:
        st.error("Please upload image and enter location")