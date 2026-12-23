
import pandas as pd
import streamlit as st
from datetime import datetime

# Page settings
st.set_page_config(
    page_title="CallTrack",
    page_icon="📞",
    layout="centered"
)

# Application title
st.title("📞 CallTrack")
st.write("Incoming Call Management for Sales Team")

# Load customer database
df = pd.read_csv("leads.csv")

# Phone number input
incoming_number = st.text_input(
    "Enter Incoming Phone Number",
    placeholder="Enter phone number"
)

# Search button
if st.button("Search Customer"):

    if incoming_number.strip():

        incoming_number = incoming_number.strip()[-10:]

        customer = df["phone"].astype(str).str.strip().str[-10:]

        if incoming_number in customer.values:

            customer_details = df.loc[
                customer == incoming_number
            ].iloc[0]

            st.success("Existing Customer Found!")

            st.subheader("Customer Details")

            st.write("**Lead ID:**", customer_details["lead_id"])
            st.write("**Name:**", customer_details["name"])
            st.write("**Phone:**", customer_details["phone"])
            st.write("**Location:**", customer_details["location"])
            st.write("**Father's Name:**", customer_details["father_name"])
            st.write("**Mother's Name:**", customer_details["mother_name"])
            st.write("**College:**", customer_details["college"])
            st.write("**Pipeline:**", customer_details["pipeline"])

            st.subheader("Previous Interaction")

            st.write("**Last Handled By:**", customer_details["last_handled_by"])
            st.write("**Previous Calls:**", customer_details["call_count"])
            st.write("**Last Call Date:**", customer_details["last_call_date"])
            st.write("**Last Call Notes:**", customer_details["last_call_notes"])

            st.info(
                "Current Date & Time: "
                + datetime.now().strftime("%d-%m-%Y %H:%M:%S")
            )

        else:
            st.warning("NEW CUSTOMER")
            st.write("This phone number is not available in the database.")

    else:
        st.error("Please enter a phone number.")
