import cv2

image = cv2.imread("image_drawing/python.png")

if image is None:
    print("image could not load")
else:
    print("Image loaded successfully")

    pt1 = (50,100)
    pt2 = (300, 100)
    color = (205,17,33)
    thickness = 4

    cv2.line(image,pt1, pt2, color, thickness)

    cv2.imshow("Line Drawing ", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()