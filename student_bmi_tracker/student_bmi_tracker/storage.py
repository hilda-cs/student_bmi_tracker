"""CSV persistence for Student BMI Tracker."""

import csv
from pathlib import Path

DATA_FILE = "students_records.csv"
FIELDNAMES = ["ID", "Name", "Gender", "Age", "Height", "Weight", "BMI", "Status"]


def load_students_from_file():
    """Load all records from the CSV in the current working directory."""
    path = Path(DATA_FILE)
    if not path.exists():
        return []

    students = []
    try:
        with path.open(mode="r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                students.append({
                    "ID": int(row["ID"]),
                    "Name": row["Name"],
                    "Gender": row["Gender"],
                    "Age": int(row["Age"]),
                    "Height": float(row["Height"]),
                    "Weight": float(row["Weight"]),
                    "BMI": float(row["BMI"]),
                    "Status": row["Status"],
                })
    except (OSError, KeyError, TypeError, ValueError, csv.Error) as exc:
        print(f"Error loading file: {exc}")
        return []
    return students


def save_students_to_file(students):
    """Replace the CSV with the supplied records, retaining the original schema."""
    try:
        with Path(DATA_FILE).open(mode="w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            writer.writeheader()
            writer.writerows(students)
    except (OSError, csv.Error) as exc:
        print(f"Error saving to file: {exc}")
