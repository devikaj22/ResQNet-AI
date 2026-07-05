import streamlit as st

st.set_page_config(page_title="Register Citizen", page_icon="👤")

st.title("👤 Citizen Registration")

st.markdown("### Personal Details")

name = st.text_input("Full Name")

age = st.number_input("Age", 1, 120)

gender = st.selectbox(
    "Gender",
    ["Male","Female","Other"]
)

blood = st.selectbox(
    "Blood Group",
    [
        "A+","A-",
        "B+","B-",
        "AB+","AB-",
        "O+","O-"
    ]
)

phone = st.text_input("Phone Number")

aadhaar = st.text_input("Government ID (Optional)")

st.markdown("---")

st.markdown("### Emergency Contacts")

contact1 = st.text_input("Emergency Contact 1")

contact2 = st.text_input("Emergency Contact 2")

st.markdown("---")

st.markdown("### Face Registration")

face = st.file_uploader(
    "Upload Face Image",
    type=["jpg","jpeg","png"]
)

st.markdown("---")

st.markdown("### Vehicle Details")

vehicle = st.text_input("Vehicle Number")

vehicle_type = st.selectbox(
    "Vehicle Type",
    [
        "Bike",
        "Car",
        "Truck",
        "Bus",
        "Auto",
        "Other"
    ]
)

st.markdown("---")

anonymous = st.checkbox("Hide personal information from police unless legally required")

if st.button("Register Citizen"):

    st.success("Citizen Registered Successfully!")

    st.balloons()