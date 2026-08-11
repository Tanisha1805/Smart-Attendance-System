import os
import sys
import pandas as pd

from report_generator import generate_report
from email_sender import send_email


def clear_attendance():

    df = pd.DataFrame(
        columns=[
            "Name",
            "Status",
            "Time"
        ]
    )

    df.to_csv(
        "attendance/attendance.csv",
        index=False
    )

    print(
        "\nAttendance Reset Successful"
    )


while True:

    print("\n")
    print("=" * 40)
    print(" SMART ATTENDANCE SYSTEM ")
    print("=" * 40)

    print("1. Register Student")
    print("2. Start Attendance")
    print("3. Generate Report")
    print("4. Send Email")
    print("5. New Attendance Session")
    print("6. Exit")

    choice = input(
        "\nEnter Choice: "
    )

    if choice == "1":

        os.system(
    f'"{sys.executable}" register_face.py'
)

    elif choice == "2":

        os.system(
    f'"{sys.executable}" face_recognition_system.py'
)

    elif choice == "3":

        generate_report()

    elif choice == "4":

        send_email()

    elif choice == "5":

        clear_attendance()

    elif choice == "6":

        print(
            "\nThank You"
        )

        break

    else:

        print(
            "\nInvalid Choice"
        )