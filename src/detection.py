import cv2
face_cascade = cv2.CascadeClassifier("src/haarcascade_frontalface_default.xml")
cap=cv2.VideoCapture(0,cv2.CAP_DSHOW)

while True:
    ret,frame = cap.read()

    if not ret:
        break
    
    gray = cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)

    faces=face_cascade.detectMultiScale(gray,1.3,5)
    print("face detected:",len(faces))

    for (x,y,w,h) in faces:
        cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,0),2)

    cv2.imshow("face detection",frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
cap.release()
cv2.destroyAllWindows()

