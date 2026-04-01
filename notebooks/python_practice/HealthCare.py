import pandas as pd

data = {
    "patient_id": list(range(1001, 1021)),
    "name": [
        "Alice Smith", "Bob Jones", "Cathy Lee", "Daniel Kim", "Eva Patel",
        "Frank Wu", "Grace Brown", "Hector Diaz", "Ivy Chen", "Jack Miller",
        "Kara Nguyen", "Leo Garcia", "Maya Johnson", "Nina Roberts", "Omar Ali",
        "Priya Singh", "Quinn Hall", "Rosa Lopez", "Sam Turner", "Tina Zhao"
    ],
    "age": [34, 57, 45, 62, 29, 51, 40, 68, 23, 77, 33, 49, 54, 60, 41, 37, 72, 28, 66, 52],
    "gender": ["F", "M", "F", "M", "F", "M", "F", "M", "F", "M", "F", "M", "F", "F", "M", "F", "M", "F", "M", "F"],
    "blood_pressure_systolic": [118, 148, 130, 160, 110, 142, 126, 155, 105, 170, 115, 138, 145, 150, 122, 128, 165, 117, 148, 135],
    "blood_pressure_diastolic": [76, 92, 85, 98, 70, 88, 82, 96, 68, 104, 72, 90, 89, 94, 78, 80, 100, 73, 92, 84],
    "heart_rate": [72, 84, 78, 90, 68, 82, 76, 88, 70, 92, 74, 80, 85, 87, 75, 77, 91, 71, 83, 79],
    "a1c": [5.6, 7.8, 6.4, 8.1, 5.0, 6.9, 5.8, 7.4, 4.9, 8.6, 5.7, 6.2, 7.0, 7.9, 5.5, 6.1, 8.0, 5.2, 7.2, 6.7],
    "cholesterol_total": [190, 240, 220, 250, 180, 230, 200, 245, 170, 260, 185, 225, 235, 248, 195, 205, 255, 175, 238, 210],
    "bmi": [23.4, 31.2, 29.5, 33.8, 21.7, 30.4, 28.1, 34.0, 20.8, 36.5, 24.0, 29.0, 32.1, 33.0, 27.6, 26.2, 35.1, 22.5, 31.5, 28.8],
    "smoker": ["no", "yes", "no", "yes", "no", "yes", "no", "yes", "no", "yes", "no", "yes", "yes", "yes", "no", "no", "yes", "no", "yes", "no"],
    "diagnosis": [
        "healthy", "hypertension", "chronic_kidney_disease", "hypertension", "healthy",
        "type2_diabetes", "healthy", "hypertension", "healthy", "hypertension",
        "pre-diabetes", "type2_diabetes", "hyperlipidemia", "type2_diabetes", "obesity",
        "healthy", "hypertension", "healthy", "hyperlipidemia", "type2_diabetes"
    ],
    "medications": [
        "none", "amlodipine", "lisinopril", "losartan", "none",
        "metformin", "none", "amlodipine", "none", "losartan",
        "none", "metformin", "atorvastatin", "insulin", "none",
        "none", "amlodipine", "none", "atorvastatin", "metformin"
    ],
    "last_visit": [
        "2026-03-10", "2026-03-15", "2026-02-28", "2026-03-12", "2026-03-05",
        "2026-03-02", "2026-02-20", "2026-03-17", "2026-03-07", "2026-03-18",
        "2026-03-01", "2026-03-08", "2026-03-11", "2026-03-16", "2026-03-04",
        "2026-03-09", "2026-03-14", "2026-03-06", "2026-03-13", "2026-03-03"
    ]
}

df = pd.DataFrame(data)
df["last_visit"] = pd.to_datetime(df["last_visit"])

print(df) 