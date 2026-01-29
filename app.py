from flask import Flask, render_template, request, redirect, url_for, flash
from datetime import datetime, timedelta
from flask import send_from_directory

import os

from config import *
from db import *
from excel_utils import append_patient
from email_utils import send_email
from pdf_utils import generate_bill_pdf

from data import (
    MINOR_SYMPTOMS_KB,
    MAJOR_SYMPTOM_SPECIALITY,
    SYMPTOM_DATA
)

app = Flask(__name__)
app.secret_key = APP_SECRET_KEY

init_db()

# ---------------- HOME ----------------
@app.route("/")
def index():
    return render_template("index.html")


# ---------------- MINOR SYMPTOMS ----------------
@app.route("/minor", methods=["GET", "POST"])
def minor():
    advice = None
    selected = None

    if request.method == "POST":
        selected = request.form.get("symptom")
        advice = MINOR_SYMPTOMS_KB.get(selected)

    return render_template(
        "minor.html",
        symptoms=MINOR_SYMPTOMS_KB,
        advice=advice,
        selected=selected
    )


# ---------------- MAJOR SYMPTOMS + APPOINTMENT ----------------
@app.route("/major", methods=["GET", "POST"])
def major():
    hospitals = list_hospitals()

    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        phone = request.form["phone"]
        age = request.form.get("age")
        gender = request.form.get("gender")
        symptom = request.form["symptom"]
        notes = request.form.get("notes", "")
        hospital_id = int(request.form["hospital"])

        pid = create_or_get_patient(name, email, phone, age, gender)

        speciality = MAJOR_SYMPTOM_SPECIALITY.get(symptom, "General Physician")
        appt_date = (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d")

        create_appointment(pid, hospital_id, speciality, notes, appt_date)

        hospital = [h for h in hospitals if h[0] == hospital_id][0]
        hospital_label = f"{hospital[1]} – {hospital[3]}"

        append_patient([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            name, age, gender, email, phone,
            symptom, speciality,
            hospital_label,
            appt_date, notes
        ])

        email_body = f"""
Hello {name},

Your appointment has been booked successfully.

📅 Date: {appt_date}
🩺 Speciality: {speciality}
🏥 Hospital: {hospital_label}
📝 Notes: {notes or 'NA'}

Please arrive 10 minutes early.

— Smart Health Assistant
"""
        send_email(email, "Appointment Confirmation", email_body)

        flash("Appointment booked successfully!", "success")
        return render_template(
            "success.html",
            type="appointment",
            appt_id=pid,
            date=appt_date,
            speciality=speciality,
            hospital=hospital_label,
            excel_path="Major-Project-Smart-Health-Assistant/patients.xlsx",
            email_sent=True
        )


    return render_template(
        "major.html",
        hospitals=hospitals,
        symptoms=MAJOR_SYMPTOM_SPECIALITY
    )


# ---------------- BILLING ----------------
@app.route("/billing", methods=["GET", "POST"])
def billing():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        phone = request.form["phone"]

        selected_items = {}
        total = 0.0

        # ✅ ONLY items actually selected in UI
        for key, value in request.form.items():
            if key.startswith("item_"):
                item = key.replace("item_", "")
                price = float(value)
                selected_items[item] = price
                total += price

        # Save bill
        pid = create_or_get_patient(name, email, phone)
        bill_id = create_bill(pid, str(selected_items), total)

        last_appt = get_last_appointment(pid)
        next_appt = (datetime.now() + timedelta(days=7)).strftime("%Y-%m-%d")

        pdf_path = os.path.join(INVOICE_DIR, f"SHA_Invoice_{bill_id}.pdf")

        generate_bill_pdf(
            pdf_path=pdf_path,
            bill_id=bill_id,
            patient_name=name,
            email=email,
            phone=phone,
            items_dict=selected_items,
            total_amount=total,
            last_appt_info=last_appt,
            next_appt_date=next_appt
        )

        # Email body (Tkinter-style)
        items_text = ""
        for item, price in selected_items.items():
            items_text += f"- {item}: ₹{price:.2f}\n"

        appt_text = "NA"
        if last_appt:
            appt_text = (
                f"- Last Appointment: {last_appt[0]} on {last_appt[1]}\n"
                f"- Suggested Next Follow-up: {next_appt}"
            )

        email_body = f"""
Hello {name},

Your bill (#{bill_id}) has been generated.

Items:
{items_text}
Total Amount: ₹{total:.2f}

Appointment Summary:
{appt_text}

A PDF copy of your invoice is attached. You can download and keep it for your records.

Thank you!
— Smart Health Assistant
"""

        send_email(
            email,
            "Your Hospital Bill & Invoice",
            email_body,
            attachments=[pdf_path]
        )

        flash("Bill generated & emailed successfully!", "success")
        return render_template(
            "success.html",
            type="billing",
            bill_id=bill_id,
            name=name,
            total=f"{total:.2f}",
            pdf_path=pdf_path,
            email_sent=True
        )


    return render_template("billing.html", symptoms=SYMPTOM_DATA)

# ---------------- DASHBOARD ----------------
@app.route("/dashboard")
def dashboard():
    stats = get_dashboard_stats()
    patients = get_all_patients()
    appointments = get_all_appointments()
    bills = get_all_bills()

    return render_template(
        "dashboard.html",
        stats=stats,
        patients=patients,
        appointments=appointments,
        bills=bills
    )
# ---------------- DOWNLOAD INVOICE PDF ----------------
@app.route("/download/invoice/<int:bill_id>")
def download_invoice(bill_id):
    filename = f"SHA_Invoice_{bill_id}.pdf"
    return send_from_directory(
        INVOICE_DIR,
        filename,
        as_attachment=True
    )

# ---------------- SUCCESS ----------------
@app.route("/success")
def success():
    return render_template("success.html")


# ---------------- RUN ----------------
if __name__ == "__main__":
    app.run(debug=True)
