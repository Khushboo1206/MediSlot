
from llm_extractor import extract_patient_details

message = "My name is Rahul. I want a cardiology appointment on 24 November 2026 at 10 AM."

result = extract_patient_details(message)

print("Extracted Patient Details:")
print(result)
