import cv2

# Load the image
image = cv2.imread("phase2/photo.jpg")


if image is not None:
    cropped = image[100:200, 50:150]

    cv2.imshow("Original image", image)
    cv2.imshow("Cropped", cropped)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
