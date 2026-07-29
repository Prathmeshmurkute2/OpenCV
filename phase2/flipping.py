import cv2

image  = cv2.imread("phase2/photo.jpg")

if image is None:
    print("could not load image")
else:
    flipped_horizontal = cv2.flip(image, 1)
    flip_vertical = cv2.flip(image, 0)
    flipped_both = cv2.flip(image, -1)

    cv2.imshow("Original" , image)
    cv2.imshow("Flipped horizontal",flipped_horizontal)
    cv2.imshow("Flipped vertical", flip_vertical)
    cv2.imshow("Flipped both", flipped_both)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
