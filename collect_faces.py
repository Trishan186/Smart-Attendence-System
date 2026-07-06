import cv2
import os

student_name = input("Enter Student Name: ")

folder = os.path.join("dataset", student_name)
os.makedirs(folder, exist_ok=True)

face_detector = cv2.CascadeClassifier(
    "haarcascades/haarcascade_frontalface_default.xml"
)

camera = cv2.VideoCapture(0)

count = 0

while True:

    ret, frame = camera.read()

    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_detector.detectMultiScale(
        gray,
        scaleFactor=1.3,
        minNeighbors=5
    )

    for (x, y, w, h) in faces:

        face = frame[y:y+h, x:x+w]

        count += 1

        filename = os.path.join(folder, f"{count}.jpg")

        cv2.imwrite(filename, face)

        cv2.rectangle(frame, (x, y), (x+w, y+h), (0,255,0), 2)

        cv2.putText(
            frame,
            f"Images: {count}",
            (10,30),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0,255,0),
            2
        )

    cv2.imshow("Collect Faces", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

    if count >= 50:
        break

camera.release()
cv2.destroyAllWindows()

print("Dataset collection completed!")