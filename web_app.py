from flask import Flask, render_template

from email_sender import send_email
from pdf_reports import generate_pdf
from report_generator import get_report_data
import os

app = Flask(__name__)

def get_report_data():

    import pandas as pd

    

    students = pd.read_csv("students.csv")
    attendance = pd.read_csv("attendance/attendance.csv")

    present_students = attendance["Name"].tolist()
    all_students = students["Name"].tolist()

    absent_students = []

    for student in all_students:

        if student not in present_students:

            absent_students.append(student)

    total_students = len(all_students)

    present_count = len(present_students)

    absent_count = len(absent_students)

    percentage = (
        present_count /
        total_students
    ) * 100

    return {
        "present": present_students,
        "absent": absent_students,
        "total": total_students,
        "present_count": present_count,
        "absent_count": absent_count,
        "percentage": round(percentage,2)
    }

@app.route("/generate_pdf")
def pdf():

    pdf_file = generate_pdf()

    pdf_name = os.path.basename(pdf_file)

    return f"""
    <h1>PDF Generated Successfully</h1>

    <a href="/static/reports/{pdf_name}" target="_blank">
        Open PDF Report
    </a>

    <br><br>

    <a href="/">Back To Dashboard</a>
    """


@app.route("/generate_pdf/<filename>")
def generate_pdf_date(filename):

    try:

        pdf_path = generate_pdf()

        return redirect("/" + pdf_path)

    except Exception as e:

        return f"""
        <h2>PDF Generation Failed</h2>
        <p>{str(e)}</p>
        <a href="/">Back</a>
        """

@app.route("/")
def home():

    import pandas as pd

    students = pd.read_csv(
        "students.csv"
    )

    # attendance = pd.read_csv(
    #     "attendance/attendance.csv"
    # )
    from datetime import datetime
    import os

    today = datetime.now().strftime("%Y-%m-%d")

    today_file = f"attendance_history/{today}.csv"

    if os.path.exists(today_file):
     attendance = pd.read_csv(today_file)
    else:
     attendance = pd.DataFrame(columns=["Name"])
    total_students = len(students)

    if len(attendance) > 0:
      present_count = len(attendance["Name"].unique())
    else:
      present_count = 0

    absent_count = (
        total_students -
        present_count
    )

    percentage = 0

    if total_students > 0:

        percentage = round(
            (
                present_count /
                total_students
            ) * 100,
            2
        )

        students = pd.read_csv("students.csv")

    student_names = students["Name"].tolist()

    return render_template(
        "index.html",
        total=total_students,
        present=present_count,
        absent=absent_count,
        percentage=percentage,
        student_names=student_names

    )


@app.route("/start_attendance")
def start_attendance():
    import pandas as pd

    pd.DataFrame(
    columns=[
        "Name",
        "Status",
        "Time"
    ]
).to_csv(
    "attendance/attendance.csv",
    index=False
)
    # import os

    # os.system(
    #     "python face_recognition_system.py"
    # )
    import subprocess
    import sys

    subprocess.run(
        [
        sys.executable,
     "face_recognition_system.py"
        ]
)

    return """
    <h1>Attendance Completed Successfully</h1>

    <a href="/">Back to Dashboard</a>
    """
@app.route("/pdf_history")
def pdf_history():

    import os

    files = os.listdir("attendance_history")

    html = "<h1>PDF Reports</h1>"

    for file in files:

        html += f"""
        <p>
        {file}
        <a href="/generate_pdf/{file}">
        Generate PDF
        </a>
        </p>
        """

    return html

@app.route("/generate_report")
def report():

    from datetime import datetime

    data = get_report_data()

    today = datetime.now().strftime(
        "%d-%m-%Y"
    )

    present_html = ""

    for student in data["present"]:

        present_html += f"""
        <tr>
            <td>{student}</td>
            <td style='color:green'>
                Present
            </td>
        </tr>
        """

    absent_html = ""

    for student in data["absent"]:

        absent_html += f"""
        <tr>
            <td>{student}</td>
            <td style='color:red'>
                Absent
            </td>
        </tr>
        """

    return f"""
    <html>

    <head>

    <style>

    body{{
        font-family:Segoe UI;
        background:#f4f6f9;
        padding:30px;
    }}

    .card{{
        background:white;
        padding:20px;
        border-radius:15px;
        box-shadow:0px 2px 10px lightgray;
    }}

    table{{
        width:100%;
        border-collapse:collapse;
        margin-top:20px;
    }}

    th,td{{
        border:1px solid #ddd;
        padding:12px;
        text-align:left;
    }}

    th{{
        background:#2a5298;
        color:white;
    }}

    </style>

    </head>

    <body>

    <div class="card">

    <h1>Attendance Report</h1>

    <h3>Date: {today}</h3>

    <h2>Present Students</h2>

    <table>

    <tr>
        <th>Name</th>
        <th>Status</th>
    </tr>

    {present_html}

    </table>

    <br>

    <h2>Absent Students</h2>

    <table>

    <tr>
        <th>Name</th>
        <th>Status</th>
    </tr>

    {absent_html}

    </table>

    <br>

    <h3>Total Students: {data["total"]}</h3>

    <h3>Present: {data["present_count"]}</h3>

    <h3>Absent: {data["absent_count"]}</h3>

    <h3>Attendance Percentage: {data["percentage"]}%</h3>

    <br>

    <a href="/">Back To Dashboard</a>

    </div>

    </body>

    </html>
    """
    
# @app.route("/generate_report")
# def report():

#     pdf_file = generate_pdf()

#     pdf_name = pdf_file.split("/")[-1]

#     return f"""
#     <h1>PDF Generated Successfully</h1>

#     <a href="/static/reports/{pdf_name}" target="_blank">
#         Open PDF Report
#     </a>

#     <br><br>

#     <a href="/">Back to Dashboard</a>
#     """


@app.route("/send_email")
def email():

    send_email()

    return """
    <h1>✅ Email Sent Successfully</h1>

    <p>Attendance report has been emailed.</p>

    <br>

    <a href="/">Back to Dashboard</a>
    """


@app.route("/attendance_history")
def attendance_history():

    import os

    files = sorted(
        os.listdir("attendance_history"),
        reverse=True
    )

    html = """
    <h1>Attendance History</h1>
    """

    for file in files:

        html += f"""
        <p>
            <a href="/attendance/{file}">
                📅 {file}
            </a>
        </p>
        """

    html += """
    <br>
    <a href="/">Back To Dashboard</a>
    """

    return html


@app.route("/attendance/<filename>")
def view_attendance(filename):

    import pandas as pd

    file_path = f"attendance_history/{filename}"

    attendance = pd.read_csv(file_path)

    table = attendance.to_html(
        index=False
    )

    return f"""
    <h1>Attendance For {filename}</h1>

    {table}

    <br>

    <a href="/attendance_history">
        Back
    </a>
    """


@app.route("/Registered_students")
def Registered_students():

    import pandas as pd

    students = pd.read_csv(
        "students.csv"
    )

    table = students.to_html(
        index=False
    )

    return f"""
    <h1>👥 Registered Students</h1>

    {table}

    <br>

    <a href="/" style="
    padding:10px 20px;
    background:#007bff;
    color:white;
    text-decoration:none;
    border-radius:5px;">
    Back To Dashboard
    </a>
    """


@app.route("/view_history/<filename>")
def view_history(filename):

    import pandas as pd

    file_path = (
        f"attendance_history/{filename}"
    )

    attendance = pd.read_csv(
        file_path
    )

    table = attendance.to_html(
        index=False
    )

    return f"""
    <h1>{filename}</h1>

    {table}

    <br>

    <a href="/attendance_history">
    Back
    </a>
    """


@app.route("/register_New_student")
def register_New_student():

    return """
    <h1>Register New Student</h1>

    <form action="/save_student">

        <input
            type="text"
            name="name"
            placeholder="Enter Student Name"
            required
        >

        <br><br>

        <button type="submit">
            Start Face Registration
        </button>

    </form>

    <br>

    <a href="/">Back</a>
    """

@app.route("/save_student")
def save_student():

    from flask import request

    import subprocess
    import sys

    student_name = request.args.get(
        "name"
    )

    subprocess.run(
        [
            sys.executable,
            "register_face.py",
            student_name
        ]
    )

    return f"""
    <h1>{student_name} Registered Successfully</h1>

    <a href="/">Back To Dashboard</a>
    """


@app.route("/students")
def students():
    import pandas as pd
    students = pd.read_csv("students.csv")

    names = students["Name"].tolist()

    return render_template(
        "students.html",
        students=names
    )
if __name__ == "__main__":

    app.run(
        debug=True
    )