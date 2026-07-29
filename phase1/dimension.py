import cv2;

image = cv2.imread("Screenshot 2025-06-14 132955.png")


if image is not None:
    h,w,c = image.shape
    print(f"Image loaded:\nHeight: {h}\nWidth: {w}\nChannels: {c}")
else:
    print("Could not load image")