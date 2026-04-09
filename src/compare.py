import face_recognition

img1 = face_recognition.load_image_file("dataset/mehdi/0.jpg")
img2= face_recognition.load_image_file("dataset/mehdi/1.jpg")

enc1 = face_recognition.face_encodings(img1)[0]
enc2 = face_recognition.face_encodings(img2)[0]

result = face_recognition.compare_faces([enc1],enc2)
print("same person? ",result[0])


