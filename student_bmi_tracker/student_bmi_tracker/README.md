# Student BMI Tracker

A small, menu-driven Python command-line application for recording student measurements, calculating BMI, viewing and searching records, deleting records, and plotting a class-level BMI-category distribution. It is organized into three focused modules so the CLI, BMI logic, and CSV persistence are easy to understand and maintain.

> **Health and safeguarding notice:** This project is an educational record-keeping demonstration, not a clinical tool. BMI is a screening measure and does not diagnose health, nutrition, or fitness. Do not use its categories to make decisions about an individual student; consult a qualified health professional for appropriate assessment.

## Features

- Add students with unique IDs, names, gender selection, and age in whole years.
- Validate positive, finite height (cm) and weight (kg) before calculating BMI.
- Calculate BMI and assign the original four labels: Underweight, Healthy weight, Overweight, and Obese.
- View all records, search by student ID, and delete a record by ID.
- Plot the distribution of stored BMI labels as a pie chart.
- Store records in a simple UTF-8 CSV file.

## Project layout

```text
student_bmi_tracker/
├── main.py             # Menu and CLI operations, reporting, and chart
├── calculations.py     # BMI calculation and measurement validation
├── storage.py          # CSV loading and saving
├── requirements.txt    # Third-party dependency
└── README.md
```

## Requirements

- Python 3.9 or newer
- Matplotlib (the only third-party Python dependency)

## Installation and run

Open a terminal and change to the project directory (the directory containing `main.py`). Then install the dependency and start the program:

```bash
python -m pip install -r requirements.txt
python main.py
```

On some systems the Python command is `python3`:

```bash
python3 -m pip install -r requirements.txt
python3 main.py
```

The interactive menu offers: add a student, view all students, search by ID, delete by ID, plot the class distribution, and exit. The chart requires a graphical Matplotlib backend.

## BMI calculation and interpretation

BMI is calculated as `weight_kg / (height_m ** 2)` and rounded to two decimal places. The program retains these fixed boundaries:

| BMI | Display label |
| --- | --- |
| Below 18.5 | Underweight |
| 18.5 to below 25.0 | Healthy weight |
| 25.0 to below 30.0 | Overweight |
| 30.0 or above | Obese |

The input age is restricted to 2–65 years, preserving the scope of the original tracker. **That age restriction does not make these fixed thresholds suitable for children.** In particular, the program does not calculate age- and sex-specific pediatric BMI percentiles or z-scores. It also does not account for individual clinical context, and BMI categories are not a medical diagnosis. Do not interpret this chart or labels as a health assessment.

## Data file and privacy

On first run, the app starts with an empty list. When a record is added or deleted, the complete record list is saved to `students_records.csv` in the **current working directory** (normally the project directory when you follow the run instructions). If the file does not exist, it is created with a header row. The CSV is local, plain-text data; it is not encrypted, uploaded, or automatically backed up. Anyone with access to the file or computer may be able to read it. Use fictional data for demonstrations, secure the computer and backups appropriately, and follow applicable consent, school, and privacy requirements before handling real student information. Do not commit personal records to a public repository.

## Current limitations

- The CSV is a lightweight local store: there is no database, multi-user access control, encryption, audit history, or automated backup.
- There is no edit-record operation, export/report workflow, or automated chart saving; the chart is displayed interactively.
- BMI labels use fixed boundaries for everyone. They are not pediatric percentile classifications, do not reflect individual health context, and must not be treated as diagnosis or treatment guidance.
- The age range (2–65 inclusive) is only an input rule inherited by this simple tracker; it is not a clinical endorsement of BMI use throughout that range.
- Gender choices are limited to Female and Male, matching the original simple interface and not representing all identities or clinical conventions.

## Possible future work

- Add pediatric BMI-for-age percentile or z-score assessment using an appropriate, documented reference standard, with age- and sex-specific interpretation and qualified clinical oversight. Such a feature should not be represented as a diagnosis.
- Add optional, evidence-informed exercise and nutrition education for weight loss or obesity-related goals. Any such material must be non-prescriptive, age-appropriate, avoid unsafe dieting or stigmatizing language, and clearly direct users to a qualified healthcare professional—especially for children, pregnancy, medical conditions, or any proposed weight-loss plan. The application should not prescribe diets, exercise treatment, or weight loss.
- Add data editing, tests, configurable storage paths, and privacy-conscious backup/export options.

## Repository hygiene

Keep `students_records.csv` and any real student data out of source control. A minimal `.gitignore` could include:

```gitignore
__pycache__/
*.py[cod]
students_records.csv
.venv/
```
