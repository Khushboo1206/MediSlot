
import pandas as pd

CSV_FILE = "doctor_slots.csv"


def get_available_slots(department, date):
    df = pd.read_csv(CSV_FILE, keep_default_na=False, dtype=str)

    slots = df[
        (df["department"].str.lower() == department.lower()) &
        (df["date"] == date) &
        (df["status"].str.lower() == "available")
    ]

    return slots[["doctor_name", "department", "date", "time"]]


def book_appointment(patient_name, department, date, preferred_time):
    df = pd.read_csv(CSV_FILE, keep_default_na=False, dtype=str)

    available = df[
        (df["department"].str.lower() == department.lower()) &
        (df["date"] == date) &
        (df["time"].str.lower() == preferred_time.lower()) &
        (df["status"].str.lower() == "available")
    ]

    if available.empty:

        alternatives = get_available_slots(department, date)

        return {
            "success": False,
            "message": "Sorry, your preferred slot is unavailable.",
            "alternatives": alternatives.to_dict(orient="records")
        }

    index = available.index[0]

    df.at[index, "status"] = "Booked"
    df.at[index, "patient_name"] = patient_name

    df.to_csv(CSV_FILE, index=False)

    return {
        "success": True,
        "message": "Appointment booked successfully!",
        "doctor": df.at[index, "doctor_name"],
        "department": department,
        "date": date,
        "time": preferred_time,
        "patient": patient_name
    }
