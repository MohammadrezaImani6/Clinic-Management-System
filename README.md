# 🏥 Clinic Management System

A console-based **Clinic Management System** built with **Python**, **SQLite**, and **Object-Oriented Programming (OOP)**.  
This project demonstrates CRUD operations, database relationships, SQL JOIN queries, and clean project structure.

---

## ✨ Features

### 👤 Patient Management
- Add a new patient
- View all patients
- Update patient information
- Delete a patient
- Prevent deleting patients with existing appointments

### 👨‍⚕️ Doctor Management
- Add a new doctor
- View all doctors
- Update doctor information
- Delete a doctor
- Prevent deleting doctors with existing appointments

### 📅 Appointment Management
- Create appointments
- View appointments using SQL JOIN
- Update appointments
- Delete appointments
- Validate patient and doctor IDs before creating appointments

---

## 🗄 Database Design

The project uses **three related tables**.

```
Patients
│
├── id
├── name
├── phone
└── created_at

Doctors
│
├── id
├── name
├── specialty
├── phone
└── created_at

Appointments
│
├── id
├── patient_id  → Patients.id
├── doctor_id   → Doctors.id
├── appointment_date
└── description
```

Relationships:

- One Patient → Many Appointments
- One Doctor → Many Appointments

---

## 🛠 Technologies

- Python 3
- SQLite3
- SQL
- Object-Oriented Programming (OOP)

---

## 📂 Project Structure

```
Clinic-Management-System/
│
├── database.py
├── manager.py
├── models.py
├── main.py
├── README.md
├── requirements.txt
├── .gitignore
└── clinic.db
```

---

## 🚀 Getting Started

Clone the repository

```bash
git clone https://github.com/MohammadrezaImani6/patient-management-system.git
```

Go to the project folder

```bash
cd patient-management-system
```

Run the application

```bash
python main.py
```

---

## 📚 Concepts Practiced

- Object-Oriented Programming
- SQLite Database
- CRUD Operations
- SQL JOIN
- Primary Keys
- Foreign Keys
- Input Validation
- Clean Code
- Project Structure

---

## 💻 Sample Menu

```
========================================
      CLINIC MANAGEMENT SYSTEM
========================================

1. Add Patient
2. Show Patients
3. Update Patient
4. Delete Patient

5. Add Doctor
6. Show Doctors
7. Update Doctor
8. Delete Doctor

9. Create Appointment
10. Show Appointments
11. Update Appointment
12. Delete Appointment

0. Exit
========================================
```

---

## 🎯 Future Improvements

- Search patients by name
- Search appointments by date
- Export data to CSV/PDF
- Authentication system
- Graphical User Interface (Tkinter)
- REST API with Flask or Django
- PostgreSQL support
- SQLAlchemy ORM

---

## 👨‍💻 Author

**Mohammadreza Imani**

GitHub:
https://github.com/MohammadrezaImani6

---

## ⭐ If you like this project

Give it a ⭐ on GitHub!