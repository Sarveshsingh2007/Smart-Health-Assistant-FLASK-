# 🏥 Smart Health Assistant – Flask Web App

A **full-stack healthcare management web application** built with **Python & Flask** that provides **patient management, symptom analysis, appointment booking, billing system, PDF invoice generation, email notifications, and an interactive admin dashboard**.

---

## 📌 Project Overview

**Smart Health Assistant (Flask Version)** is a web-based healthcare management system designed for **clinics and hospitals** to manage:

- Patients  
- Appointments  
- Symptoms  
- Billing  
- Invoices  
- Email communication  

All through a **centralized web dashboard** accessible via browser.

This version is the **web upgrade** of the desktop (Tkinter) Smart Health Assistant.

---

## 🌐 Web Features

### 🧑‍⚕️ 1. Patient Management
- Add new patients  
- Store:
  - Name, Age, Email, Phone, Gender  
- View patient list on dashboard  
- Data stored in **SQLite database**

---

### 🩺 2. Symptom Analysis
Supports:
- Minor symptoms (OTC guidance)  
- Major symptoms (specialist mapping)  

Suggests:
- Medicines  
- Care instructions  
- Doctor consultation when needed  

---

### 📅 3. Appointment Booking
- Book appointments via web form  
- Auto-assigns:
  - Hospital  
  - Specialist  
  - Next-day slot  
- Sends **email confirmation**  
- Stores in database  

---

### 💳 4. Billing System
Hospital services:
- Consultation  
- Blood Test  
- X-Ray  
- MRI  
- ECG  
- ICU  

Add:
- Medicines  
- Custom services  

Features:
- Auto-calculates total bill  
- Generates **PDF invoice**  
- Sends invoice via email  

---

### 📊 5. Admin Dashboard
Central dashboard shows:
- Total patients  
- Total appointments  
- Total bills generated  
- Recent activities  
- Patient records table  
- Billing history  

---

### 📧 6. Email System
- Uses **SMTP (Gmail)**  
- Sends:
  - Appointment confirmation  
  - Billing invoice  
- Attaches:
  - PDF invoice  
- Email credentials stored securely in **`.env` file**

---

## 🖥️ Screens / Pages

- `/` → Home page  
- `/dashboard` → Admin dashboard  
- `/patients` → Patient records  
- `/appointments` → Appointment list  
- `/billing` → Billing system  
- `/invoice/<id>` → PDF invoice  

---

## 🛠️ Tech Stack

### Backend
- Python  
- Flask  
- SQLite  
- SQLAlchemy (optional)

### Frontend
- HTML  
- CSS  
- Bootstrap  
- Jinja2 Templates  

### Other Tools
- `reportlab` – PDF invoices  
- `openpyxl` – Excel export  
- `smtplib` – Email system  
- `python-dotenv` – Environment variables  

---
