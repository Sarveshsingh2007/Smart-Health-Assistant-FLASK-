# ---------------------------- MINOR SYMPTOMS ---------------------------- #

MINOR_SYMPTOMS_KB = {
    "Fever (low-grade)": {
        "otc": ["Paracetamol 500 mg (as needed, max 3x/day)"],
        "food": ["Hydration: water, ORS, soups", "Light meals: khichdi, fruits", "Rest adequately"],
        "cautions": ["Avoid alcohol with paracetamol", "If fever > 3 days or > 101.5°F, consult doctor"],
    },
    "Headache (tension)": {
        "otc": ["Paracetamol 500 mg (as needed)"],
        "food": ["Hydrate well", "Short walk / neck stretches", "Reduce screen time temporarily"],
        "cautions": ["Avoid taking on empty stomach if it upsets you", "Severe/recurrent headaches -> doctor"],
    },
    "Common Cold": {
        "otc": ["Cetirizine 10 mg (night)", "Steam inhalation (non-drug)"],
        "food": ["Warm fluids: ginger tea, soup", "Honey+ginger (if not diabetic)"],
        "cautions": ["Drowsiness with cetirizine (avoid driving)", "If wheeze/shortness of breath -> doctor"],
    },
    "Acidity": {
        "otc": ["Antacid gel/tablet (OTC)"],
        "food": ["Small frequent meals", "Avoid spicy/oily, late-night eats", "Elevate head while sleeping"],
        "cautions": ["Persistent pain/black stools -> doctor"],
    },
    "Mild Diarrhea": {
        "otc": ["ORS (oral rehydration solution)", "Zinc 20 mg once daily (short course)"],
        "food": ["Banana, rice, curd (if tolerable)", "Avoid street food, raw salads for a day"],
        "cautions": ["Blood in stool/high fever -> doctor"],
    },
    "Cough (dry)": {
        "otc": ["Dextromethorphan cough syrup (as per label)"],
        "food": ["Warm water, ginger-honey", "Avoid cold drinks and ice-cream"],
        "cautions": ["Persistent > 2 weeks or blood in sputum -> doctor"],
    },
    "Cough (wet/phlegm)": {
        "otc": ["Ambroxol/Expectorant syrup (OTC)"],
        "food": ["Warm water, steam inhalation", "Turmeric milk"],
        "cautions": ["If breathlessness or chest pain -> doctor"],
    },
    "Sore Throat": {
        "otc": ["Salt water gargle (non-drug)", "Lozenges (OTC)"],
        "food": ["Warm liquids: tea, soups", "Honey with warm water"],
        "cautions": ["High fever or pus in throat -> doctor"],
    },
    "Constipation (mild)": {
        "otc": ["Isabgol husk (psyllium)", "Mild stool softener if needed"],
        "food": ["High-fiber diet: fruits, vegetables, oats", "Increase water intake"],
        "cautions": ["Severe abdominal pain or bleeding -> doctor"],
    },
    "Gas / Bloating": {
        "otc": ["Simethicone tablets/drops"],
        "food": ["Avoid carbonated drinks & heavy meals", "Eat slowly, chew well"],
        "cautions": ["Recurrent bloating with weight loss -> doctor"],
    },
    "Body Ache (mild)": {
        "otc": ["Paracetamol 500 mg (as needed)"],
        "food": ["Stay hydrated", "Warm compress for sore muscles"],
        "cautions": ["If pain persistent > 1 week -> doctor"],
    },
    "Minor Skin Rash / Allergy": {
        "otc": ["Cetirizine 10 mg (night)", "Calamine lotion (topical)"],
        "food": ["Avoid known allergens", "Stay hydrated"],
        "cautions": ["Spreading rapidly / breathing difficulty -> emergency"],
    },
    "Toothache (mild)": {
        "otc": ["Paracetamol 500 mg (as needed)", "Clove oil (topical, temporary relief)"],
        "food": ["Avoid very hot/cold foods", "Soft diet temporarily"],
        "cautions": ["Persistent pain/swelling -> dentist"],
    },
    "Eye Strain / Redness": {
        "otc": ["Lubricating eye drops (artificial tears)"],
        "food": ["Rest eyes, follow 20-20-20 rule", "Stay hydrated"],
        "cautions": ["Sudden vision loss/severe pain -> eye specialist"],
    },
    "Nausea (mild)": {
        "otc": ["Domperidone (OTC in some regions)", "ORS if dehydration risk"],
        "food": ["Small frequent meals", "Ginger tea / lemon water"],
        "cautions": ["Persistent vomiting or blood in vomit -> doctor"],
    },
    "Minor Motion Sickness": {
        "otc": ["Dimenhydrinate (OTC, 30 min before travel)"],
        "food": ["Light meals before travel", "Sit near window, fresh air"],
        "cautions": ["Severe dizziness/vomiting -> doctor"],
    },
}


# ---------------------------- MAJOR SYMPTOMS ---------------------------- #

MAJOR_SYMPTOM_SPECIALITY = {
    "High Fever / Severe Pain": "General Physician",
    "Chest Pain / Breathlessness": "Cardiologist / Emergency",
    "Severe Stomach Pain": "Gastroenterologist",
    "Uncontrolled BP/Sugar": "Internal Medicine",
    "Injury / Fracture": "Orthopedic",
    "Stroke Symptoms (sudden weakness, slurred speech)": "Neurologist / Emergency",
    "Severe Headache with Vomiting / Vision loss": "Neurologist",
    "Seizures / Fits": "Neurologist",
    "Severe Allergic Reaction (Anaphylaxis)": "Emergency / Immunologist",
    "Severe Asthma Attack / Wheezing": "Pulmonologist / Emergency",
    "Severe Back Pain with Numbness/Weakness": "Orthopedic / Neurologist",
    "Severe Chest Infection / Pneumonia": "Pulmonologist",
    "Severe Dehydration / Continuous Vomiting-Diarrhea": "Gastroenterologist / Emergency",
    "Severe Bleeding / Trauma": "Emergency / Surgeon",
    "Kidney Pain / Severe Urine Blockage": "Urologist",
    "Severe Jaundice / Liver Failure signs": "Hepatologist / Gastroenterologist",
    "Severe Skin Reaction / Blistering Rash": "Dermatologist / Emergency",
    "Loss of Consciousness / Blackout": "Neurologist / Emergency",
    "Severe Eye Injury / Sudden Vision Loss": "Ophthalmologist",
    "Pregnancy Complication (bleeding, severe pain)": "Gynecologist / Emergency",
    "Child Severe Illness (Fits, High fever, Lethargy)": "Pediatrician / Emergency",
    "Severe Mental Health Crisis (Suicidal thoughts, violence)": "Psychiatrist / Emergency",
}


# ---------------------------- HOSPITALS ---------------------------- #

HOSPITALS = [
    ("CityCare Hospital", "Lucknow", "+91-900000001"),
    ("Metro Multispeciality", "Kanpur", "+91-900000002"),
    ("LifeLine Clinic", "Varanasi", "+91-900000003"),
]


# ---------------------------- BILLING / MEDICINES ---------------------------- #

SYMPTOM_DATA = {
    "High Fever / Severe Pain": {
        "speciality": "General Physician",
        "medicines": {
            "Paracetamol": 50,
            "Ibuprofen": 80,
            "Cefixime": 120,
        },
    },
    "Chest Pain / Breathlessness": {
        "speciality": "Cardiologist / Emergency",
        "medicines": {
            "Aspirin": 100,
            "Nitroglycerin": 150,
            "Clopidogrel": 200,
        },
    },
    "Severe Stomach Pain": {
        "speciality": "Gastroenterologist",
        "medicines": {
            "Omeprazole": 120,
            "Drotaverine": 90,
            "Pantoprazole": 150,
        },
    },
    "Uncontrolled BP/Sugar": {
        "speciality": "Internal Medicine",
        "medicines": {
            "Amlodipine": 90,
            "Metformin": 120,
            "Insulin": 250,
        },
    },
    "Injury / Fracture": {
        "speciality": "Orthopedic",
        "medicines": {
            "Diclofenac": 100,
            "Calcium Tablets": 80,
            "Pain Reliever Gel": 60,
        },
    },
    "Severe Mental Health Crisis (Suicidal thoughts, violence)": {
        "speciality": "Psychiatrist / Emergency",
        "medicines": {
            "Lorazepam": 120,
            "Haloperidol": 150,
            "Olanzapine": 200,
        },
    },
}
