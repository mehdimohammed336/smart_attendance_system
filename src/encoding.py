import face_recognition
import cv2

image = face_recognition.load_image_file("dataset/mehdi/0.jpg")

encodings = face_recognition.face_encodings(image)

if len(encodings)>0:
    print("enodings found")
    print(encodings[0])
else:
    print("no face detected")