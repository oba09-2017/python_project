import csv

INPUT_FILE = "student_scores.csv"
EXCLUDE = {"name", "student", "id", "total", "average", "grade", "gender"}
GRADE_RULES = [(95, "A+"), (90, "A"), (85, "B"), (80, "C"), (70, "D")]


def assign_grade(avg):
    for cutoff, grade in GRADE_RULES:
        if avg >= cutoff:
            return grade
    return "F"


def parse_score(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return 0.0


def main():
    with open(INPUT_FILE, newline="") as f:
        rows = list(csv.DictReader(f))
    print(rows)

    if not rows:
        print("No student data found in", INPUT_FILE)
        return

    subjects = [h for h in rows[0] if h.lower() not in EXCLUDE]

    for row in rows:
        scores = [parse_score(row.get(subject)) for subject in subjects]
        total = sum(scores)
        average = total / len(scores) if scores else 0.0
        row["Total"] = f"{total:.2f}"
        row["Average"] = f"{average:.2f}"
        row["Grade"] = assign_grade(average)

    averages = [float(row["Average"]) for row in rows]
    print(f"Students: {len(rows)} | Class Avg: {sum(averages) / len(averages):.2f}")

    distribution = {}
    for row in rows:
        distribution[row["Grade"]] = distribution.get(row["Grade"], 0) + 1
    print("Grade distribution:", distribution)

    with open(INPUT_FILE, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    print(f"Saved updated results to {INPUT_FILE}")


if __name__ == "__main__":
    main()
