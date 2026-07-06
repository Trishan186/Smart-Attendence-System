import os
import cv2
import numpy as np

# Load the face recognizer
recognizer = cv2.face.LBPHFaceRecognizer_create()

faces = []
labels = []

label = 0

dataset_path = "dataset"

for person_name in os.listdir(dataset_path):

    person_folder = os.path.join(dataset_path, person_name)

    if not os.path.isdir(person_folder):
        continue

    for image_name in os.listdir(person_folder):

        image_path = os.path.join(person_folder, image_name)

        image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)

        if image is None:
            continue

        faces.append(image)
        labels.append(label)

    label += 1

print("Total Images:", len(faces))

recognizer.train(faces, np.array(labels))

recognizer.save("trainer.yml")

print("Model Trained Successfully!")