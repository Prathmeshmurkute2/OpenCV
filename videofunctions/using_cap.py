try:
    import cv2
except ImportError as e:
    raise ImportError("cv2 module is not installed. Install OpenCV-Python with 'pip install opencv-python'.") from e

cap = cv2.VideoCapture(0)

while True:
    ret , frame = cap.read()

    if not ret:
        print("Could not read frame")
        break

    cv2.imshow("Webcam Feed", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'): #& 0xFF is and operator 113==113 true
        print("Quiting....")
        break

cap.release()
cv2.destroyAllWindows()