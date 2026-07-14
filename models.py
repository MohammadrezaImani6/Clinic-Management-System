class Patient:
    def __init__(self, name, phone, created_at):
        self.name = name
        self.phone = phone
        self.created_at = created_at


class Doctor:
    def __init__(self, name, specialty, phone, created_at):
        self.name = name
        self.specialty = specialty
        self.phone = phone
        self.created_at = created_at


class Appointment:
    def __init__(self, patient_id, doctor_id, appointment_date, description):
        self.patient_id = patient_id
        self.doctor_id = doctor_id
        self.appointment_date = appointment_date
        self.description = description
