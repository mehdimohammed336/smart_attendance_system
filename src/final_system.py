import face_recognition
import cv2
import os
import time
from datetime import datetime


def mark_attendance(name):
    with open("attendance.csv", "a+", newline='') as f:
        f.seek(0)
        data = f.readlines()

        today = datetime.now().strftime("%Y-%m-%d")
        already_marked = False

        for line in data:
            entry = line.strip().split(",")

            if len(entry)>=3:
                saved_name = entry[0].strip()
                saved_date = entry[2].strip()

                if saved_name.lower() == name.lower() and saved_date == today:
                    already_marked = True
                    break

        if not already_marked:
            now = datetime.now()
            time_string = now.strftime("%H:%M:%S")
            date_string = now.strftime("%Y-%m-%d")
            f.write(f"{name},{time_string},{date_string}\n")
            print(f"{name} marked for today")
        else:
            print(f"{name} already marked for today")


known_encodings = []
known_names = []

dataset_path = "dataset"

for person_name in os.listdir(dataset_path):
    person_folder = os.path.join(dataset_path, person_name)

    for image_name in os.listdir(person_folder):
        image_path = os.path.join(person_folder, image_name)

        image = face_recognition.load_image_file(image_path)
        encodings = face_recognition.face_encodings(image)

        if len(encodings) > 0:
            known_encodings.append(encodings[0])
            known_names.append(person_name)

print("Dataset loaded successfully")


cap = cv2.VideoCapture(0)

print("Starting camera...")

last_marked ={}

while True:
    ret, frame = cap.read()

    if not ret:
        print("Frame not recieved")
        break

    
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    
    face_locations = face_recognition.face_locations(rgb_frame)
    face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)

    
    for (top, right, bottom, left), face_encoding in zip(face_locations, face_encodings):

       
        matches = face_recognition.compare_faces(known_encodings, face_encoding)

        name = "Unknown"

        if True in matches:
            match_index = matches.index(True)
            name = known_names[match_index]

            if name not in last_marked or time.time() - last_marked[name] >10:
                mark_attendance(name)
                last_marked[name] = time.time()

        
        cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)

        
        cv2.putText(frame, name, (left, top-10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)

    cv2.imshow("Smart Attendance System", frame)

    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()