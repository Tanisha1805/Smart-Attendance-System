import cv2
import os

import sys

student_name = sys.argv[1]

student_folder = f"faces/{student_name}"

if not os.path.exists(student_folder):
    os.makedirs(student_folder)

camera = cv2.VideoCapture(0)

count = 0

while True:

    success, frame = camera.read()

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    cv2.imshow("Register Face", frame)

    key = cv2.waitKey(1)

    if key == ord('s'):

        count += 1

        filename = f"{student_folder}/{count}.jpg"

        cv2.imwrite(filename, gray)

        print(f"Image {count} Saved")

    elif key == 27:
        break

camera.release()
cv2.destroyAllWindows()
