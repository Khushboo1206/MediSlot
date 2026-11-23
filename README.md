
# MediSlot AI 🏥
### LLM-Powered Hospital Appointment Booking Chatbot

MediSlot AI is an AI-powered hospital appointment booking assistant that allows patients to book appointments using natural language.

The application uses Google Gemini to extract patient details and Python to check doctor availability and book appointments.

## 🚀 Features

- Chat-based hospital appointment booking.
- Extracts patient details using Google Gemini LLM.
- Supports Cardiology, Dermatology, Orthopedics and Neurology.
- Checks doctor availability from a CSV file.
- Automatically updates appointment status after booking.
- Prevents duplicate bookings.
- Suggests alternative slots when the preferred slot is unavailable.
- Interactive Streamlit interface.

## 🛠️ Technologies Used

- Python
- Streamlit
- Google Gemini API
- Pandas
- CSV
- Python Dotenv

## 📁 Project Structure

```text
MediSlot/
│
├── app.py
├── llm_extractor.py
├── booking.py
├── doctor_slots.csv
├── requirements.txt
├── README.md
├── .env
├── .gitignore
└── screenshots/
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Khushboo1206/MediSlot.git
cd MediSlot
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Gemini API Key

Create a `.env` file in the project directory.

```env
GEMINI_API_KEY=your_gemini_api_key
```

Get your API key from Google AI Studio.

**Important:** Never upload your API key or `.env` file to GitHub.

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser, usually at:

`http://localhost:8501`

## 💡 How It Works

1. Patient enters an appointment request in natural language.
2. Gemini extracts the patient's name, department, date and preferred time.
3. Extracted information is returned in JSON format.
4. Python checks the availability of the requested slot in `doctor_slots.csv`.
5. If available, the appointment is booked.
6. The CSV file is updated with the patient's name and booking status.
7. If unavailable, alternative appointment slots are suggested.

## 🧪 Example Input

```text
My name is Rahul. I want a Cardiology appointment
on 24 November 2026 at 10 AM.
```

## 📸 Screenshots

Add your application screenshots in the `screenshots/` folder.

## 🔮 Future Enhancements

- Database integration using PostgreSQL.
- Doctor login and patient authentication.
- Real-time appointment availability.
- Appointment cancellation and rescheduling.
- Email and SMS booking notifications.

## ⚠️ Disclaimer

MediSlot AI is an educational prototype that uses sample doctor schedules. It is not connected to a real hospital and should not be used for actual medical appointments or real patient information.

## 👩‍💻 Author

**Khushboo Nimje**

B.Tech – Computer Science and Engineering  
MIT Art, Design and Technology University, Pune

GitHub: https://github.com/Khushboo1206
