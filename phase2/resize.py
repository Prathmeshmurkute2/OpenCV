import cv2

# Load the image
image = cv2.imread("phase2/photo.jpg")

if image is None:
    print("Image not found")
else:
    print("Image loaded")

    # Resize the image
    resized = cv2.resize(image, (300, 300))

    # Display the original and resized images
    cv2.imshow("Original Image", image)
    cv2.imshow("Resized Image", resized)

    # Save the resized image
    cv2.imwrite("resized_output.png", resized)

    # Wait for a key press and close the windows
    cv2.waitKey(0)
    cv2.destroyAllWindows()