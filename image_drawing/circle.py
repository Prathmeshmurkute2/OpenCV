import cv2

image = cv2.imread("image_drawing/python.png")

if image is None:
    print("image could not load")
else:
    print("Image loaded successfully")

    cv2.circle(image, (150,150), 50, (255,0,0),-1)

    cv2.imshow("image focusing circle ", image)

    cv2.waitKey(0)
    cv2.destroyAllWindows()