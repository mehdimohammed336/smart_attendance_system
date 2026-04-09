import cv2
import os

face_cascade = cv2.CascadeClassifier("src/haarcascade_frontalface_default.xml")
name="mehdi1"
if not os.path.exists("dataset"):
    os.makedirs("dataset")

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
count = 0
print("press s to save")
while True:
    ret, frame = cap.read()
    if not ret:
        break
    gray = cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray,1.3,5)

    for (x,y,w,h) in faces:
        cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,0),2)
        
        face = frame[y:y+h,x:x+w]
        
        key=cv2.waitKey(1)

        if key == ord('s'):
            filename = f"dataset/{name}_{count}.jpg"
            cv2.imwrite(filename,face)
            print("saved:",filename)
            count += 1
    
    cv2.imshow("face capture:",frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
cap.release()
cv2.destroyAllWindows()
