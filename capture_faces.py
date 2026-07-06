import cv2
import os

# Ask for student's name
student_name = input("Enter Student Name: ")

# Create a folder for the student
folder = os.path.join("dataset", student_name)
os.makedirs(folder, exist_ok=True)

# Open webcam
camera = cv2.VideoCapture(0)

count = 0

while True:

    ret, frame = camera.read()

    if not ret:
        print("Could not access webcam.")
        break

    cv2.imshow("Capture Faces", frame)

    key = cv2.waitKey(1)

    # Press S to save an image
    if key == ord('s'):
        count += 1
        filename = os.path.join(folder, f"{count}.jpg")
        cv2.imwrite(filename, frame)
        print("Saved:", filename)

    # Press Q to quit
    elif key == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()