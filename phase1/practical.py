import cv2

image = cv2.imread("photo.jpg")

if image is not None:
    cv2.imshow("Image is loading", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    s = input("Enter 'save' or 'gray': ").lower()

    if s == "save":
        n = input("Give file name (without extension): ")
        cv2.imwrite(n + ".png", image)
        print("Image saved successfully.")

    elif s == "gray":
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        cv2.imshow("Grayscale Image", gray)
        cv2.waitKey(0)
        cv2.destroyAllWindows()

    else:
        print("Invalid choice.")

else:
    print("Image is not loaded.")