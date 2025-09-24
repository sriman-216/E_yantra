import cv2 as cv
import os
# Load the image
arena = cv.imread('/home/sriman/Desktop/eYantra/task2/Task_3C/sample.png')

# Define the coordinates for the region you want to crop
coordinates_list = [
        (120, 170, 159, 209), 
        (335, 385, 146, 196),  
        (336, 386, 465, 515),  
        (469, 519, 461, 511),  
        (598, 648, 155, 205)  
    ]
event_list = []

output_directory = "eventcrops"

# Ensure the output directory exists, create it if not
os.makedirs(output_directory, exist_ok=True)
i=0
for coords in coordinates_list:
    y1, y2, x1, x2 = coords
    cropped_image = arena[y1:y2, x1:x2]
    cropped_image= cv.resize(cropped_image, (224, 224),interpolation=cv.INTER_LINEAR )
    filename = f"event_{i + 1}.jpg"
    i=i+1
    # Define the complete file path
    file_path = os.path.join(output_directory, filename)

    # Save the cropped image to the specified path
    cv.imwrite(file_path, cropped_image)
    event_list.append(file_path)

# Crop the image


# Save the cropped image to a file (optional)
# cv2.imwrite('cropped_image.jpg', cropped_image)
