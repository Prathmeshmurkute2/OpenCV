import cv2

image = cv2.imread("image_drawing/python.png")

if image is None:
    print("image could not load")
else:
    print("Image loaded successfully")

    cv2.putText(image, "Hello prathmesh",(50 , 300), cv2.FONT_HERSHEY_SIMPLEX, 1.2 ,(25,25,255),2)

    cv2.imshow("Adding text over image",image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()