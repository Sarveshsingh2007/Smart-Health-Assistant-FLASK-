import os
from dotenv import load_dotenv

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

load_dotenv(os.path.join(BASE_DIR, "lock.env"))

DB_PATH = os.path.join(BASE_DIR, "smart_health.db")
EXCEL_PATH = os.path.join(BASE_DIR, "patients.xlsx")
INVOICE_DIR = os.path.join(BASE_DIR, "invoices")

EMAIL_SENDER = os.getenv("SHA_EMAIL")
EMAIL_PASSWORD = os.getenv("SHA_EMAIL_PASS")

APP_SECRET_KEY = "smart-health-secret"
