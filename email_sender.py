import smtplib
import pandas as pd

from email.mime.text import MIMEText


def send_email():

    students = pd.read_csv(
        "students.csv"
    )

    attendance = pd.read_csv(
        "attendance/attendance.csv"
    )

    present_students = attendance[
        "Name"
    ].tolist()

    all_students = students[
        "Name"
    ].tolist()

    absent_students = []

    for student in all_students:

        if student not in present_students:

            absent_students.append(
                student
            )

    total_students = len(
        all_students
    )

    present_count = len(
        present_students
    )

    absent_count = len(
        absent_students
    )

    attendance_percentage = (
        present_count /
        total_students
    ) * 100

    message = f"""
Attendance Report

Present Students:
{chr(10).join(present_students)}

Absent Students:
{chr(10).join(absent_students)}

Total Students: {total_students}
Present: {present_count}
Absent: {absent_count}

Attendance Percentage: {attendance_percentage:.2f}%
"""

    sender_email = "stanisha1805@gmail.com"

    app_password = "vidq vzan ufvw upwb"

    mentor_emails = [
        "stanisha1805@gmail.com"
    ]

    try:

        print("Connecting...")

        server = smtplib.SMTP(
            "smtp.gmail.com",
            587,
            timeout=15
        )

        server.starttls()

        print("Logging in...")

        server.login(
            sender_email,
            app_password
        )

        print("Login successful")

        for mentor_email in mentor_emails:

            msg = MIMEText(
                message
            )

            msg["Subject"] = (
                "Daily Attendance Report"
            )

            msg["From"] = sender_email

            msg["To"] = mentor_email

            print(
                "Sending to:",
                mentor_email
            )

            server.send_message(
                msg
            )

            print(
                "✓ Sent Successfully"
            )

        server.quit()

        print(
            "All Emails Sent Successfully"
        )

    except Exception as e:

        print("ERROR:")
        print(e)