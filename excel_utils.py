from openpyxl import Workbook, load_workbook
import os
from config import EXCEL_PATH

def ensure_excel():
    if not os.path.exists(EXCEL_PATH):
        wb = Workbook()
        ws = wb.active
        ws.append([
            "Timestamp","Name","Age","Gender","Email","Phone",
            "Major Symptom","Speciality","Hospital","Appt Date","Notes"
        ])
        wb.save(EXCEL_PATH)

def append_patient(data):
    ensure_excel()
    wb = load_workbook(EXCEL_PATH)
    ws = wb.active
    ws.append(data)
    wb.save(EXCEL_PATH)
