import cv2
import os
import numpy as np

from attendance_manager import mark_attendance

faces = []
labels = []
names = {}

label_id = 0

print("Loading student faces...")

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

# -------------------------
# LOAD TRAINING DATA
# -------------------------
for student_name in os.listdir("faces"):

    student_folder = os.path.join("faces", student_name)

    if os.path.isdir(student_folder):

        names[label_id] = student_name

        for image_name in os.listdir(student_folder):

            image_path = os.path.join(student_folder, image_name)

            image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)

            if image is None:
                continue

            faces_detected = face_cascade.detectMultiScale(
                image,
                scaleFactor=1.1,
                minNeighbors=5
            )

            for (x, y, w, h) in faces_detected:

                face = image[y:y+h, x:x+w]

                face = cv2.resize(face, (200, 200))

                face = cv2.equalizeHist(face)

                faces.append(face)
                labels.append(label_id)

        label_id += 1


if len(faces) == 0:
    print("No training images found.")
    exit()

labels = np.array(labels)

print("Loaded Students:", names)
print("Total Images:", len(faces))

print("Training recognizer...")

recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.train(faces, labels)

print("Training Completed")

# -------------------------
# CAMERA
# -------------------------
camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not camera.isOpened():
    print("Could not open camera")
    exit()

print("Camera Started")
print("Press ESC to stop attendance")

recognized_students = set()

# -------------------------
# LIVE LOOP
# -------------------------
while True:

    success, frame = camera.read()

    if not success:
        continue

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    detected_faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=6,
        minSize=(80, 80)
    )

    for (x, y, w, h) in detected_faces:

        face = gray[y:y+h, x:x+w]

        try:
            face = cv2.resize(face, (200, 200))
            face = cv2.equalizeHist(face)

            label, confidence = recognizer.predict(face)

            name = names.get(label, "Unknown")

            print(f"Predicted: {name} | Confidence: {confidence}")

            # Decide display name
            display_name = "Unknown"
            color = (0, 0, 255)

            if confidence < 90:   # IMPORTANT: slightly relaxed threshold
                display_name = name
                color = (0, 255, 0)

                if name not in recognized_students:
                    mark_attendance(name)
                    recognized_students.add(name)

            # DRAW FIRST (important order fix)
            cv2.rectangle(frame, (x, y), (x+w, y+h), color, 2)

            cv2.putText(
                frame,
                display_name,
                (x, y - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.9,
                color,
                2
            )

        except Exception as e:
            print("Prediction Error:", e)

    # 🔥 IMPORTANT: show OUTSIDE loop (fix flicker issue)
    cv2.imshow("Smart Attendance System", frame)

    key = cv2.waitKey(1) & 0xFF
    if key == 27:
        break