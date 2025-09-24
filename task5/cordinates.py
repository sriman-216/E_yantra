import cv2
import os
from datetime import datetime

# Specify the camera index (0 for the default camera)
camera_index = 2  # Change this to the index of the camera you want to use
output_directory = "./cal"

# Create output directory if it doesn't exist
os.makedirs(output_directory, exist_ok=True)

# Create a VideoCapture object
cap = cv2.VideoCapture(camera_index)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1920)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 1080)

# Check if the camera opened successfully
if not cap.isOpened():
    print("Error: Could not open camera.")
    exit()

# Create the window
cv2.namedWindow('MyWindow', cv2.WINDOW_NORMAL)  # WINDOW_NORMAL allows resizing

# Start capturing and displaying frames
while cap.isOpened():
    ret, frame = cap.read()

    if not ret:
        print("Error: Failed to capture frame.")
        break

    # Display the frame
    cv2.imshow('MyWindow', frame)

    # Resize the window
    cv2.resizeWindow('MyWindow', 800, 600)

    # Create a timestamp for the filename
    timestamp = datetime.now().strftime("%M%S")
    filename = f"captured_{timestamp}.jpg"

    file_path = os.path.join(output_directory, filename)

    # Save the frame to the specified file
    cv2.imwrite(file_path, frame)

    # Exit the loop if 'q' is pressed
    if cv2.waitKey(0) & 0xFF == ord('q'):
        break

# Release the VideoCapture and close the window
cap.release()
cv2.destroyAllWindows()
