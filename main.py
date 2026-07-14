from database import create_tables
from maneger import ClinicManager
from models import Patient, Doctor, Appointment
from datetime import datetime

manager = ClinicManager()


def menu():
    print("\n" + "=" * 40)
    print("      CLINIC MANAGEMENT SYSTEM")
    print("=" * 40)
    print("1. Add Patient")
    print("2. Show Patients")
    print("3. Update Patient")
    print("4. Delete Patient")
    print("-" * 40)
    print("5. Add Doctor")
    print("6. Show Doctors")
    print("7. Update Doctor")
    print("8. Delete Doctor")
    print("-" * 40)
    print("9. Create Appointment")
    print("10. Show Appointments")
    print("11. Update Appointment")
    print("12. Delete Appointment")
    print("-" * 40)
    print("0. Exit")
    print("=" * 40)


create_tables()

while True:
    menu()

    choice = input("Select an option: ")

    if choice == "1":
        name = input("Name: ")
        phone = input("Phone: ")
        created_at = datetime.now().strftime("%Y-%m-%d")

        patient = Patient(name, phone, created_at)
        manager.add_patient(patient)
        print("Patient added successfully.")

    elif choice == "2":
        manager.show_patients()

    elif choice == "3":
        try:
            patient_id = int(input("ID: "))
        except ValueError:
            print("Invalid ID.")
            continue
        name = input("Name: ")
        phone = input("Phone: ")
        created_at = datetime.now().strftime("%Y-%m-%d")
        patient = Patient(name, phone, created_at)
        manager.update_patient(patient_id, patient)

    elif choice == "4":
        try:
            patient_id = int(input("ID: "))
        except ValueError:
            print("Invalid ID.")
            continue
        manager.delete_patient(patient_id)

    elif choice == "5":
        name = input("Name: ")
        specialty = input("Specialty: ")
        phone = input("Phone: ")
        created_at = datetime.now().strftime("%Y-%m-%d")

        doctor = Doctor(name, specialty, phone, created_at)
        manager.add_doctor(doctor)
        print("Doctor added successfully.")

    elif choice == "6":
        manager.show_doctors()

    elif choice == "7":
        try:
            doctor_id = int(input("ID: "))
        except ValueError:
            print("Invalid ID.")
            continue
        name = input("Name: ")
        phone = input("Phone: ")
        specialty = input("Specialty: ")
        created_at = datetime.now().strftime("%Y-%m-%d")
        doctor = Doctor(name, specialty, phone, created_at)
        manager.update_doctor(doctor_id, doctor)

    elif choice == "8":
        try:
            doctor_id = int(input("ID: "))
        except ValueError:
            print("Invalid ID.")
            continue
        manager.delete_doctor(doctor_id)

    elif choice == "9":
        try:
            patient_id = int(input("Patient ID: "))
            doctor_id = int(input("Doctor ID: "))
        except ValueError:
            print("Invalid ID.")
            continue
        appointment_date = input("Appointment Date (YYYY-MM-DD): ")
        try:
            datetime.strptime(appointment_date, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format. Use YYYY-MM-DD")
            continue
        description = input("Description: ")
        appointment = Appointment(patient_id, doctor_id, appointment_date, description)
        manager.create_appointment(appointment)

    elif choice == "10":
        manager.show_appointments()

    elif choice == "11":
        try:
            appointment_id = int(input("ID: "))
            patient_id = int(input("Patient ID: "))
            doctor_id = int(input("Doctor ID: "))
        except ValueError:
            print("Invalid ID.")
            continue
        appointment_date = input("Appointment Date (YYYY-MM-DD): ")
        try:
            datetime.strptime(appointment_date, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format. Use YYYY-MM-DD")
            continue
        description = input("Description: ")
        appointment = Appointment(patient_id, doctor_id, appointment_date, description)
        manager.update_appointment(appointment_id, appointment)

    elif choice == "12":
        try:
            appointment_id = int(input("ID: "))
        except ValueError:
            print("Invalid ID.")
            continue
        manager.delete_appointment(appointment_id)

    elif choice == "0":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")
