from database import get_connection


class ClinicManager:
    def print_patient(self, patient):
        print(f"ID: {patient['id']}")
        print(f"Name: {patient['name']}")
        print(f"Phone: {patient['phone']}")
        print(f"Created At: {patient['created_at']}")
        print()

    def add_patient(self, patient):
        connection, cursor = get_connection()
        cursor.execute(
            "INSERT INTO patients(name,phone,created_at) VALUES (?,?,?)",
            (patient.name, patient.phone, patient.created_at),
        )
        connection.commit()
        connection.close()

    def show_patients(self):
        connection, cursor = get_connection()
        cursor.execute("SELECT * FROM patients")
        rows = cursor.fetchall()
        if not rows:
            print("No patients found.")
            connection.close()
            return
        for patient in rows:
            self.print_patient(patient)
        connection.close()

    def print_doctor(self, doctor):
        print(f"ID: {doctor['id']}")
        print(f"Name: {doctor['name']}")
        print(f"Specialty: {doctor['specialty']}")
        print(f"Phone: {doctor['phone']}")
        print(f"Created At: {doctor['created_at']}")
        print()

    def add_doctor(self, doctor):
        connection, cursor = get_connection()
        cursor.execute(
            "INSERT INTO doctors(name,specialty,phone,created_at) VALUES (?,?,?,?)",
            (doctor.name, doctor.specialty, doctor.phone, doctor.created_at),
        )
        connection.commit()
        connection.close()

    def show_doctors(self):
        connection, cursor = get_connection()
        cursor.execute("SELECT * FROM doctors")
        rows = cursor.fetchall()
        if not rows:
            print("No doctors found.")
            connection.close()
            return
        for doctor in rows:
            self.print_doctor(doctor)
        connection.close()

    def patient_exists(self, patient_id):
        connection, cursor = get_connection()
        cursor.execute("""SELECT * FROM patients WHERE id =?""", (patient_id,))
        row = cursor.fetchone()
        connection.close()
        return row is not None

    def doctor_exists(self, doctor_id):
        connection, cursor = get_connection()
        cursor.execute("""SELECT * FROM doctors WHERE id =?""", (doctor_id,))
        row = cursor.fetchone()
        connection.close()
        return row is not None

    def create_appointment(self, appointment):
        connection, cursor = get_connection()
        if not self.patient_exists(appointment.patient_id):
            print("Patient not found.")
            connection.close()
            return
        if not self.doctor_exists(appointment.doctor_id):
            print("Doctor not found.")
            connection.close()
            return
        cursor.execute(
            """INSERT INTO appointments(patient_id,doctor_id,appointment_date,description)
            VALUES (?,?,?,?)""",
            (
                appointment.patient_id,
                appointment.doctor_id,
                appointment.appointment_date,
                appointment.description,
            ),
        )
        connection.commit()
        connection.close()

    def print_appointment(self, appointment):
        print(f"Appointment ID: {appointment['id']}")
        print(f"Patient: {appointment['patient_name']}")
        print(f"Doctor: {appointment['doctor_name']}")
        print(f"Specialty: {appointment['specialty']}")
        print(f"Date: {appointment['appointment_date']}")
        print(f"Description: {appointment['description']}")
        print()

    def show_appointments(self):
        connection, cursor = get_connection()
        cursor.execute("""SELECT
    appointments.id,
    patients.name AS patient_name,
    doctors.name AS doctor_name,
    doctors.specialty,
    appointments.appointment_date,
    appointments.description
FROM appointments
JOIN patients
ON appointments.patient_id = patients.id
JOIN doctors
ON appointments.doctor_id = doctors.id;""")

        rows = cursor.fetchall()
        if not rows:
            print("No appointments found.")
            connection.close()
            return
        for appointment in rows:
            self.print_appointment(appointment)
        connection.close()

    def update_patient(self, patient_id, patient):
        connection, cursor = get_connection()
        if not self.patient_exists(patient_id):
            print("Patient not found.")
            connection.close()
            return
        cursor.execute(
            "UPDATE patients SET name=?,phone=?,created_at=? WHERE id=?",
            (
                patient.name,
                patient.phone,
                patient.created_at,
                patient_id,
            ),
        )

        connection.commit()
        print("Patient updated successfully.")
        connection.close()

    def update_doctor(self, doctor_id, doctor):
        connection, cursor = get_connection()
        if not self.doctor_exists(doctor_id):
            print("Doctor not found.")
            connection.close()
            return
        cursor.execute(
            "UPDATE doctors SET name=?,phone=?,specialty=?,created_at=? WHERE id=?",
            (
                doctor.name,
                doctor.phone,
                doctor.specialty,
                doctor.created_at,
                doctor_id,
            ),
        )

        connection.commit()
        print("Doctor updated successfully.")
        connection.close()

    def patient_has_appointments(self, patient_id):
        connection, cursor = get_connection()
        cursor.execute(
            "SELECT COUNT(*) FROM appointments WHERE patient_id=?", (patient_id,)
        )
        row = cursor.fetchone()
        connection.close()
        return row[0] > 0

    def delete_patient(self, patient_id):
        connection, cursor = get_connection()
        if not self.patient_exists(patient_id):
            print("Patient not found.")
            connection.close()
            return
        if self.patient_has_appointments(patient_id):
            print("Cannot delete patient.")
            connection.close()
            return
        else:
            cursor.execute("DELETE FROM patients WHERE id =?", (patient_id,))
            connection.commit()
            print("Patient deleted successfully.")
            connection.close()

    def doctor_has_appointments(self, doctor_id):
        connection, cursor = get_connection()
        cursor.execute(
            "SELECT COUNT(*) FROM appointments WHERE doctor_id=?", (doctor_id,)
        )
        row = cursor.fetchone()
        connection.close()
        return row[0] > 0

    def delete_doctor(self, doctor_id):
        connection, cursor = get_connection()
        if not self.doctor_exists(doctor_id):
            print("Doctor not found.")
            connection.close()
            return
        if self.doctor_has_appointments(doctor_id):
            print("Cannot delete doctor.")
            connection.close()
            return
        else:
            cursor.execute("DELETE FROM doctors WHERE id =?", (doctor_id,))
            connection.commit()
            print("Doctor deleted successfully.")
            connection.close()

    def appointment_exists(self, appointment_id):
        connection, cursor = get_connection()
        cursor.execute("""SELECT * FROM appointments WHERE id =?""", (appointment_id,))
        row = cursor.fetchone()
        connection.close()
        return row is not None

    def update_appointment(self, appointment_id, appointment):
        connection, cursor = get_connection()
        if not self.appointment_exists(appointment_id):
            print("Appointment not found.")
            connection.close()
            return
        if not self.patient_exists(appointment.patient_id):
            print("Patient not found.")
            connection.close()
            return
        if not self.doctor_exists(appointment.doctor_id):
            print("Doctor not found.")
            connection.close()
            return
        cursor.execute(
            """UPDATE appointments SET patient_id = ?,
    doctor_id = ?,
    appointment_date = ?,
    description = ?
WHERE id = ?""",
            (
                appointment.patient_id,
                appointment.doctor_id,
                appointment.appointment_date,
                appointment.description,
                appointment_id,
            ),
        )
        connection.commit()
        print("Appointment updated successfully.")
        connection.close()

    def delete_appointment(self, appointment_id):
        connection, cursor = get_connection()
        if not self.appointment_exists(appointment_id):
            print("Appointment not found.")
            connection.close()
            return
        cursor.execute("DELETE FROM appointments WHERE id =?", (appointment_id,))
        connection.commit()
        print("Appointment deleted successfully.")
        connection.close()
