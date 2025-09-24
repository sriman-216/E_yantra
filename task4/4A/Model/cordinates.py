import cv2

# Specify the camera index (0 for the default camera)
camera_index = 1# Change this to the index of the camera you want to use

# Create a VideoCapture object
cap = cv2.VideoCapture(camera_index)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1920)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 1080)
# Check if the camera opened successfully
if not cap.isOpened():
    print("Error: Could not open camera.")
    exit()

# Start capturing and displaying frames
while True:
    ret, frame = cap.read()

    if not ret:
        print("Error: Failed to capture frame.")
        break

    # Display the frame
    cv2.namedWindow('MyWindow', cv2.WINDOW_NORMAL)  # WINDOW_NORMAL allows resizing
    cv2.imshow('MyWindow', frame)

# Resize the window
    cv2.resizeWindow('MyWindow', 800, 600) 
    # cv2.imshow('Camera', frame)

    # Exit the loop if 'q' is pressed
    if cv2.waitKey(0) & 0xFF == ord('q'):
        cv2.destroyAllWindows()
        break

# Release the VideoCapture and close the window
cap.release()
cv2.destroyAllWindows()
