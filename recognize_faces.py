import csv
from datetime import datetime
import os
import cv2

# Load the face detector
face_detector = cv2.CascadeClassifier(
    "haarcascades/haarcascade_frontalface_default.xml"
)

# Load the trained model
recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read("trainer.yml")

# Student names
names = ["Trishan Bera"]
def mark_attendance(name):

    file_path = "attendance.csv"

    today = datetime.now().strftime("%d-%m-%Y")
    current_time = datetime.now().strftime("%H:%M:%S")

    already_marked = False

    if os.path.exists(file_path):
        with open(file_path, "r") as file:
            reader = csv.reader(file)

            next(reader, None)

            for row in reader:
                if len(row) >= 2:
                    if row[0] == name and row[1] == today:
                        already_marked = True
                        break

    if not already_marked:
        with open(file_path, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([name, today, current_time])

        print(name, "Attendance Marked")

# Open webcam
camera = cv2.VideoCapture(0)

while True:

    # Read a frame from the webcam
    ret, frame = camera.read()

    if not ret:
        break

    # Convert frame to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Detect faces
    faces = face_detector.detectMultiScale(
        gray,
        scaleFactor=1.3,
        minNeighbors=5
    )

    for (x, y, w, h) in faces:

        # Draw rectangle around the face
        cv2.rectangle(
            frame,
            (x, y),
            (x + w, y + h),
            (0, 255, 0),
            2
        )

        # Recognize the face
        face = gray[y:y+h, x:x+w]

        label, confidence = recognizer.predict(face)

        if confidence < 70:
            name = names[label]
            mark_attendance(name)
        else:
            name = "Unknown"

        # Display the name
        cv2.putText(
            frame,
            name,
            (x, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )

    # Show the webcam
    cv2.imshow("Smart Attendance System", frame)

    # Press Q to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()