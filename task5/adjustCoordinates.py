import cv2 as cv
import numpy as np
import os
# Load the image
# arena = cv.imread('/home/sriman/Desktop/eYantra/task4/4A/Model/use_3rd_2.png')


# def find_camera_index():
#     # Iterate through camera indices from 0 to 9 (you can adjust the range if needed)
#     for i in range(0,100):
#         cap = cv.VideoCapture(i)
#         if i!=2:
#             if cap.isOpened():
#                 print(f"Webcam found at index {i}.")
#                 cap.release()  # Release the camera capture
#                 return i

#     print("Webcam not found.")
#     return None
# webcam_index = int(find_camera_index())
cap = cv.VideoCapture(2)

cap.set(cv.CAP_PROP_FRAME_WIDTH, 1920)
cap.set(cv.CAP_PROP_FRAME_HEIGHT, 1080)
#   (1358,225,1264,309),
#     (1000,206,912,290),
#     (988,727,904,801),
#     (772,718,686,787),
#     (578,220,496,300)
coordinates_list = [
     (1350,225,1262,300),
    #  (1000,206,912,290),
    #   (988,714,904,801),
    #  (772,700,686,790),
    #  (578,220,496,300)
]
event_list = []

output_directory = "./cal"

# Ensure the output directory exists, create it if not
while cap.isOpened():
    # ret, arena = cap.read()
    # arena = cv.imread('/home/sriman/Desktop/eYantra/task4/4A/Model/3.png')
    ret, arena = cap.read()
    cv.imshow("frame", arena)
    h, w, _ = arena.shape

    os.makedirs(output_directory, exist_ok=True)
    i=0
    for coords in coordinates_list:
        x1, y1, x2, y2 = coords

        x2, y1, x1, y2 = int(x1), int(y1), int(x2), int(y2)

        cropped_image = arena[y1:y2, x1:x2]
        cropped_image = cv.resize(cropped_image, (200, 200))  # Specify the desired width and height
        cropped_image = cv.rotate(cropped_image, cv.ROTATE_180)
        cropped_image = cv.rotate(cropped_image, cv.ROTATE_90_CLOCKWISE)

        cropped_image= cv.resize(cropped_image, (224, 224),interpolation=cv.INTER_CUBIC )
            # cv.imshow("Resized Frame", cropped_image)
            # key = cv.waitKey(0)
        filename = f"e.jpg"
        i=i+1
            # Define the complete file path
        file_path = os.path.join(output_directory, filename)

        cv.imwrite(file_path, cropped_image)
        print(cropped_image.shape)
        cv.imshow("frame", cropped_image)
        key = cv.waitKey(0) & 0xFF
        if key == ord('q'):
            break
    if cv.waitKey(0) & 0xFF == ord('q'):
        cv.destroyAllWindows()
        break
cap.release()
cv.destroyAllWindows()   

# Crop the image


# Save the cropped image to a file (optional)
# cv.imwrite('cropped_image.jpg', cropped_image)
