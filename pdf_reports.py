import os
import pandas as pd
from datetime import datetime
from reportlab.platypus import ( SimpleDocTemplate, Paragraph, Spacer ) 
from reportlab.lib.styles import getSampleStyleSheet

def generate_pdf(history_file=None):

    if history_file is None:
        today = datetime.now().strftime("%Y-%m-%d")
        history_file = f"attendance_history/{today}.csv"

    students = pd.read_csv("students.csv")

    if os.path.exists(history_file):
        attendance = pd.read_csv(history_file)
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

    os.makedirs("static/reports", exist_ok=True)

    date = datetime.now().strftime("%d-%m-%Y")

    pdf_name = f"static/reports/Attendance_{date}.pdf"

    pdf = SimpleDocTemplate(pdf_name)

    styles = getSampleStyleSheet()

    content = []

    content.append(
        Paragraph(
            "SMART ATTENDANCE SYSTEM",
            styles["Title"]
        )
    )

    content.append(Spacer(1, 20))

    content.append(
        Paragraph(
            f"Date: {date}",
            styles["Normal"]
        )
    )

    content.append(Spacer(1, 10))

    content.append(
        Paragraph(
            "Present Students",
            styles["Heading2"]
        )
    )

    for student in present_students:
        content.append(
            Paragraph(
                student,
                styles["Normal"]
            )
        )

    content.append(Spacer(1, 10))

    content.append(
        Paragraph(
            "Absent Students",
            styles["Heading2"]
        )
    )

    for student in absent_students:
        content.append(
            Paragraph(
                student,
                styles["Normal"]
            )
        )

    content.append(Spacer(1, 10))

    content.append(
        Paragraph(
            f"Total Students: {total_students}",
            styles["Normal"]
        )
    )

    content.append(
        Paragraph(
            f"Present: {present_count}",
            styles["Normal"]
        )
    )

    content.append(
        Paragraph(
            f"Absent: {absent_count}",
            styles["Normal"]
        )
    )

    content.append(
        Paragraph(
            f"Attendance Percentage: {attendance_percentage:.2f}%",
            styles["Normal"]
        )
    )

    pdf.build(content)

    print("PDF Generated Successfully")

    return pdf_name