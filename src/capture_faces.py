import cv2
import os

if not os.path.exists("dataset"):
    os.makedirs("dataset")

cap = cv2.VideoCapture(0,cv2.CAP_DSHOW)

count=0
name = "Mehdi"
count=0
while True:
    ret,frame = cap.read()
    if not ret:
        print("failed to capture frame")
        break
    cv2.imshow("capture faces",frame)

    key = cv2.waitKey(1)
    if key == ord('s'):
        filename = f"dataset/{name}_{count}.jpg"
        cv2.imwrite(filename,frame)
        print("saved:",filename)
        count += 1
    elif key == ord('q'):
        break
cap.release()
cv2.destroyAllWindows