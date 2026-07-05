import streamlit as st

st.set_page_config(page_title="Register Vehicle", page_icon="🚗")

st.title("🚗 Vehicle Registration")

st.markdown("### Vehicle Information")

owner = st.text_input("Owner Name")

vehicle_number = st.text_input("Vehicle Number")

vehicle_type = st.selectbox(
    "Vehicle Type",
    [
        "Bike",
        "Car",
        "Truck",
        "Bus",
        "Auto",
        "Ambulance",
        "Other"
    ]
)

vehicle_color = st.text_input("Vehicle Color")

manufacturer = st.text_input("Manufacturer")

model = st.text_input("Model")

year = st.number_input(
    "Manufacturing Year",
    1990,
    2035
)

insurance = st.text_input("Insurance Number")

st.markdown("---")

vehicle_photo = st.file_uploader(
    "Upload Vehicle Photo",
    type=["jpg","jpeg","png"]
)

if st.button("Register Vehicle"):
    st.success("Vehicle Registered Successfully!")
    st.balloons()