
import os
import json
from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def extract_patient_details(patient_message):

    prompt = f"""
    You are a hospital appointment assistant.

    Extract the following information from the patient's message:
    - patient_name
    - department
    - date (format: YYYY-MM-DD)
    - preferred_time (format: HH:MM AM/PM)

    Available departments:
    Cardiology, Dermatology, Orthopedics, Neurology.

    Rules:
    1. Do not invent missing information.
    2. If any information is missing, return null for that field.
    3. Return only valid JSON.
    4. Do not include explanations or markdown.

    Example output:
    {{
        "patient_name": "Rahul",
        "department": "Cardiology",
        "date": "2026-11-24",
        "preferred_time": "10:00 AM"
    }}

    Patient message: {patient_message}
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",     contents=prompt
    )

    try:
        result = json.loads(response.text.strip())
        return result
    except (json.JSONDecodeError, AttributeError):
        return None
