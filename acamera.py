import cv2

# Step 1: Open webcam
cap = cv2.VideoCapture(0)

# Step 2: Check if camera is open
if not cap.isOpened():
    print("Camera open nahi ho raha")
    exit()

print("Camera started. Press 's' to capture image. Press 'q' to quit.")

while True:
    # Step 3: Frame read karo
    ret, frame = cap.read()
    if not ret:
        print("Frame nahi mila")
        break

    # Step 4: Show the frame
    cv2.imshow("Live Camera - Press 's' to Save, 'z' to Quit", frame)

    # Step 5: Key press check karo
    key = cv2.waitKey(1)

    if key == ord('s'):
        # Jab 's' dabao to image save karo
        cv2.imwrite("my_photo.jpg", frame)
        print("Image saved as my_photo.jpg")

    elif key == ord('z'):
        # Jab 'q' dabao to quit
        print("Exiting...")
        break

# Step 6: Cleanup
cap.release()
cv2.destroyAllWindows()