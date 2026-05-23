import json
from datetime import datetime

FILE = "data/appointments.json"

def book_appointment(name="Patient", doctor="General Physician"):
    appointment = {
        "name": name,
        "doctor": doctor,
        "date": datetime.now().strftime("%d-%m-%Y"),
        "time": datetime.now().strftime("%I:%M %p")
    }

    with open(FILE, "r+") as f:
        data = json.load(f)
        data.append(appointment)
        f.seek(0)
        json.dump(data, f, indent=2)

    return appointment
