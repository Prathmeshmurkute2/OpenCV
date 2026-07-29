import cv2;

image = cv2.imread("Screenshot 2025-06-14 132955.png")

if image is not None:
    success = cv2.imwrite("output.png", image)
    if success:
        print("Image saved successfully as 'output_python.png")
    else:
        print("Failed to save an image");

else:
    print("Error: Could not load image")
