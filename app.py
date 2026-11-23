
import streamlit as st
from llm_extractor import extract_patient_details
from booking import book_appointment, get_available_slots

# Page configuration
st.set_page_config(
    page_title="MediSlot AI",
    page_icon="🏥",
    layout="centered"
)

# Application heading
st.title("🏥 MediSlot AI")
st.subheader("Hospital Appointment Booking Assistant")

st.write(
    "Hello! I can help you book a hospital appointment. "
    "Tell me your name, department, preferred date and time."
)

st.info(
    "Available departments: Cardiology, Dermatology, "
    "Orthopedics and Neurology."
)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Chat input
user_input = st.chat_input("Enter your appointment details...")

if user_input:

    # Display patient message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.write(user_input)

    # Process patient request
    with st.chat_message("assistant"):

        with st.spinner("Understanding your request..."):

            try:
                # Extract details using Gemini
                details = extract_patient_details(user_input)

                if not details:
                    response = (
                        "Sorry, I couldn't understand your request. "
                        "Please try again."
                    )

                else:
                    required_fields = [
                        "patient_name",
                        "department",
                        "date",
                        "preferred_time"
                    ]

                    missing_fields = [
                        field for field in required_fields
                        if not details.get(field)
                    ]

                    if missing_fields:
                        response = (
                            "Please provide the following details: "
                            + ", ".join(missing_fields)
                        )

                    elif details["department"].lower() not in [
                        "cardiology",
                        "dermatology",
                        "orthopedics",
                        "neurology"
                    ]:
                        response = (
                            "Sorry, this department is not available. "
                            "Please select Cardiology, Dermatology, "
                            "Orthopedics or Neurology."
                        )

                    else:
                        # Book appointment using Python
                        result = book_appointment(
                            details["patient_name"],
                            details["department"],
                            details["date"],
                            details["preferred_time"]
                        )

                        if result["success"]:

                            response = f"""
✅ Appointment booked successfully!

Patient: {result['patient']}

Doctor: {result['doctor']}

Department: {result['department']}

Date: {result['date']}

Time: {result['time']}
"""

                        else:
                            response = result["message"]

                            # Suggest alternative slots
                            alternatives = result.get(
                                "alternatives", []
                            )

                            if alternatives:
                                response += (
                                    "\n\nAvailable alternative slots:\n"
                                )

                                for slot in alternatives:
                                    response += (
                                        f"\n• {slot['doctor_name']} "
                                        f"- {slot['time']}"
                                    )

                            else:
                                response += (
                                    "\n\nNo alternative slots available "
                                    "on this date."
                                )

            except Exception as e:
                response = (
                    "Something went wrong while processing "
                    "your appointment. Please try again."
                )
                st.error(f"Error details: {e}")

            # Display assistant response
            st.write(response)

            # Save assistant response
            st.session_state.messages.append({
                "role": "assistant",
                "content": response
            })

# Available slots section
st.divider()

st.subheader("📅 Available Appointment Slots")

department = st.selectbox(
    "Select Department",
    [
        "Cardiology",
        "Dermatology",
        "Orthopedics",
        "Neurology"
    ]
)

date = st.date_input("Select Date")

if st.button("Check Available Slots"):

    slots = get_available_slots(
        department,
        date.strftime("%Y-%m-%d")
    )

    if not slots.empty:
        st.success("Available appointments found!")
        st.dataframe(
            slots,
            use_container_width=True,
            hide_index=True
        )
    else:
        st.warning(
            "No available slots for this department and date."
        )

# Footer
st.divider()

st.caption(
    "MediSlot AI | LLM-Powered Hospital Appointment Booking System"
)
