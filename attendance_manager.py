import pandas as pd
import os
from datetime import datetime

def mark_attendance(name):
    os.makedirs("attendance", exist_ok=True)
    os.makedirs("attendance_history", exist_ok=True)

    attendance_file = "attendance/attendance.csv"
    today = datetime.now().strftime("%Y-%m-%d")
    history_file = f"attendance_history/{today}.csv"

    for file in [attendance_file, history_file]:
        if not os.path.exists(file):
            pd.DataFrame(
                columns=["Name", "Status", "Time"]
            ).to_csv(file, index=False)

    attendance = pd.read_csv(attendance_file)
    history = pd.read_csv(history_file)

    existing_names = (
        history["Name"]
        .astype(str)
        .str.lower()
        .tolist()
    )

    if name.lower() in existing_names:
        print(f"{name} already marked")
        return

    current_time = datetime.now().strftime("%H:%M:%S")

    new_row = pd.DataFrame(
        [[name, "Present", current_time]],
        columns=["Name", "Status", "Time"]
    )

    attendance = pd.concat([attendance, new_row], ignore_index=True)
    history = pd.concat([history, new_row], ignore_index=True)

    attendance.to_csv(attendance_file, index=False)
    history.to_csv(history_file, index=False)

    print(f"{name} marked present")

