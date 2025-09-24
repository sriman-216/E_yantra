import cv2

# Define a list of coordinates for cropping
coordinates_list = [
    (119, 176, 157, 214),  # Region 1
    (334, 391, 145, 202),  # Region 2
    (335, 392, 464, 521),  # Region 3
    (467, 524, 459, 516),  # Region 4
    (597, 654, 154, 211)  # Region 5
]

# Load the image
image = cv2.imread('/home/sriman/Desktop/eYantra/task2/Task_3C/sample.png')

# List to store cropped and resized images
cropped_images_list = []

# Loop through the coordinates and crop/resize the regions
for coords in coordinates_list:
    y1, y2, x1, x2 = coords
    cropped_image = image[y1:y2, x1:x2]
    cropped_image = cv2.resize(cropped_image, (200, 200))
    cropped_images_list.append(cropped_image)

# Show each cropped and resized image one by one
for cropped_image in cropped_images_list:
    cv2.imshow('Cropped Image', cropped_image)
    cv2.waitKey(0)  # Wait for a key press to proceed

# Close all OpenCV windows
cv2.destroyAllWindows()
