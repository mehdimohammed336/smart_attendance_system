import cv2
print("Program started")

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
print("Camera initialized")

while True:
    ret, frame = cap.read()

    if not ret:
        print("Failed to grab frame")
        break
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    cv2.imshow("Color frame:", frame)
    cv2.imshow("Grayscale frame:",gray)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("Exiting loop")
        break

cap.release()
cv2.destroyAllWindows()