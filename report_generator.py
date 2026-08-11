import pandas as pd
from datetime import datetime
import os


def generate_report():

    students = pd.read_csv("students.csv")

    today = datetime.now().strftime("%Y-%m-%d")
    history_file = f"attendance_history/{today}.csv"

    if os.path.exists(history_file):
        attendance = pd.read_csv(history_file)

        print("FILE:", history_file)
        print("COLUMNS:", attendance.columns.tolist())
        print(attendance.head())
        print("PRESENT:", attendance["Name"].tolist() if "Name" in attendance.columns else "NO NAME COLUMN")

    else:
        attendance = pd.DataFrame(columns=["Name"])

    present_students = attendance["Name"].tolist()
    all_students = students["Name"].tolist()

    absent_students = []

    for student in all_students:
        if student not in present_students:
            absent_students.append(student)

    total_students = len(all_students)
    present_count = len(present_students)
    absent_count = len(absent_students)

    attendance_percentage = (
        present_count / total_students * 100
        if total_students > 0 else 0
    )

    print("\nATTENDANCE REPORT")
    print("=" * 30)
    print("Date:", datetime.now().strftime("%d-%m-%Y"))

    print("\nPresent Students:")
    for student in present_students:
        print("-", student)

    print("\nAbsent Students:")
    for student in absent_students:
        print("-", student)

    print("\nStatistics")
    print("-" * 20)
    print("Total Students:", total_students)
    print("Present:", present_count)
    print("Absent:", absent_count)
    print(
        "Attendance Percentage:",
        round(attendance_percentage, 2),
        "%"
    )


def get_report_data():

    students = pd.read_csv("students.csv")

    today = datetime.now().strftime("%Y-%m-%d")
    history_file = f"attendance_history/{today}.csv"

    if os.path.exists(history_file):
        attendance = pd.read_csv(history_file)
    else:
        attendance = pd.DataFrame(columns=["Name"])

    present_students = attendance["Name"].tolist()
    all_students = students["Name"].tolist()

    absent_students = [
        student for student in all_students
        if student not in present_students
    ]

    total_students = len(all_students)
    present_count = len(present_students)
    absent_count = len(absent_students)

    attendance_percentage = (
        present_count / total_students * 100
        if total_students > 0 else 0
    )

    return {
        "present": present_students,
        "absent": absent_students,
        "total": total_students,
        "present_count": present_count,
        "absent_count": absent_count,
        "percentage": round(attendance_percentage, 2)
    }