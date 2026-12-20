import pandas as pd
import openpyxl


INPUT_FILE = "pd.csv"
SUBJECTS = ["Maths" , "History" , "Science" , "ENGILSH"]
OUTPUT_FILE = "SD.xlsx"
OUTPUT_CSV = "sd.csv"

def assign_grade(score):
    if score >= 95:
        return "A+"
    elif score >= 90:
        return "A"
    elif score >= 85:
        return "B"
    elif score >= 80:
        return "C"
    elif score >= 70:
        return "D"
    else:
        return "F"



df = pd.read_csv(INPUT_FILE)

total = df[SUBJECTS].sum(axis=1)
df["Total"] = total

avg = (df["Total"] / len(SUBJECTS)).round(1)
df["Average"] = avg

grade = df["Average"].apply(assign_grade)
df["Grade"] = grade

with open(OUTPUT_CSV, "w", newline="", encoding="utf-8") as file:
    df.to_csv(file)



with pd.ExcelWriter(OUTPUT_FILE, engine="openpyxl") as writer:
    df.to_excel(writer, index=False, sheet_name="sd")

    ws = writer.sheets["sd"]

    cols = ["Total", "Average", "Grade"]