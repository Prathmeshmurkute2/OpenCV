import cv2;

image = cv2.imread("Screenshot 2025-06-14 132955.png")


if image is not None:
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    cv2.imshow("GrayScakle image ", gray)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("Could not load the image")