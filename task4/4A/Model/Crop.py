import cv2 as cv
import numpy as np
import os

# Load the image
arena = cv.imread('/home/sriman/Desktop/eYantra/task4/4A/Model/3.png')

# Define the coordinates for the region you want to crop
coordinates_list = [
    (475*1920//1280+6 , 630*1080//720 - 0, 533*1920//1280 +4, 688*1080//720 - 3),
    (826*1920//1280+4 , 482*1080//720 - 0, 884*1920//1280 - 0, 539*1080//720 - 2),
    (831*1920//1280 +6, 333*1080//720 +1, 888*1920//1280 - 4, 390*1080//720 - 3),
    (466*1920//1280+4, 331*1080//720 + 1, 524*1920//1280 - 3, 388*1080//720 - 3),
    (477*1920//1280 + 10, 91*1080//720 +2, 537*1920//1280+3 , 149*1080//720 - 3)
]


output_directory = "event_crops"

# Ensure the output directory exists, create it if not
os.makedirs(output_directory, exist_ok=True)

event_list = []

i = 0
for coords in coordinates_list:
    x1, y1, x2, y2 = coords
    x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)

    cropped_image = arena[y1:y2, x1:x2].copy()  # Use .copy() to avoid modifying the original image
    print(cropped_image.shape)

    # Resize the cropped image
    # cropped_image = cv.resize(cropped_image, (200, 200))

    # Rotate the cropped image
    # cropped_image = cv.rotate(cropped_image, cv.ROTATE_90_CLOCKWISE)

    # Resize the cropped image again to (224, 224)
    cropped_image = cv.resize(cropped_image, (256, 256), interpolation=cv.INTER_LINEAR)

    # Display the resized image
    cv.imshow("Resized Frame", cropped_image)

    # Denoise the cropped image
    denoised_image = cv.fastNlMeansDenoisingColored(cropped_image, None, h=1, hColor=1, templateWindowSize=11,
                                                    searchWindowSize=21)
    cv.imshow('Denoised Image', denoised_image)

    # Display or save the original and noisy images
    key = cv.waitKey(0)
    filename = f"event_{i + 1}.jpg"
    i += 1

    # Define the complete file path
    file_path = os.path.join(output_directory, filename)

    # Save the cropped image to the specified path
    cv.imwrite(file_path, cropped_image)  # Save the denoised image

    event_list.append(file_path)

cv.destroyAllWindows()
