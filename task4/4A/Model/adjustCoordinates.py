import cv2 as cv
import numpy as np
import os
# Load the image
# arena = cv.imread('/home/sriman/Desktop/eYantra/task4/4A/Model/use_3rd_2.png')
import torch
import torch.nn as nn
from PIL import Image
import torch.nn.functional as F
from torchvision import datasets, models, transforms
import pathlib
from efficientnet_pytorch import EfficientNet
# DECLARING VARIABLES (DO NOT CHANGE/REMOVE THESE VARIABLES)

detected_list = []
numbering_list = []
img_name_list = []

Classes= ['combat','destroyedbuilding','fire','humanitarianaid','militaryvehicles']  

transformer = transforms.Compose([
            transforms.Resize(256),
            transforms.CenterCrop(224),
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
        ])

device = torch.device('cpu')

combat = "combat"
rehab = "humanitarianaid"
military_vehicles = "militaryvehicles"
fire = "fire"
destroyed_building = "destroyedbuilding"

def classify_event(image):
    
    # model = EfficientNet.from_pretrained('efficientnet-b0', num_classes=5)
    # # num_ftrs = model._fc.in_features
    # # model._fc = nn.Linear(num_ftrs, 5)
    # model.load_state_dict(torch.load('/home/sriman/Desktop/eYantra/task2/models/Effnet_model2.pth', map_location=device))
    model = models.resnet18(pretrained=False)
    num_ftrs = model.fc.in_features
    model.fc = nn.Linear(num_ftrs, 5)
    model.load_state_dict(torch.load('/home/sriman/Desktop/eYantra/task2/models/main_resnet18_model6.pth', map_location='cpu'))
    model = model.to(device)
    model.eval()
    # image = Image.open(image_path)
    transformed_image = transformer(image)
    transformed_image = transformed_image.unsqueeze(0)
    images = transformed_image.to(device)

    outputs = model(images)

    _,prediction=torch.max(outputs.data,1)
    value=(prediction.item())
    event=Classes[value]
    return event

def find_camera_index():
    # Iterate through camera indices from 0 to 9 (you can adjust the range if needed)
    for i in range(0,100):
        cap = cv.VideoCapture(i)
        if i!=2:
            if cap.isOpened():
                print(f"Webcam found at index {i}.")
                cap.release()  # Release the camera capture
                return i

    print("Webcam not found.")
    return None
webcam_index = int(find_camera_index())
cap = cv.VideoCapture(webcam_index)

cap.set(cv.CAP_PROP_FRAME_WIDTH, 1920)
cap.set(cv.CAP_PROP_FRAME_HEIGHT, 1080)
# 1200,19,1103,112
# 672,244,577,337
# 1210,474,1115,565
# 664,471,575,560
# 118,831,1092,920
# Define the coordinates for the region you want to crop
coordinates_list = [
    (729,762,650,840)
]
event_list = []

output_directory = "/home/sriman/Desktop/eYantra/task4/4A/Model/event_crops"

# Ensure the output directory exists, create it if not
while cap.isOpened():
    # ret, arena = cap.read()
    # arena = cv.imread('/home/sriman/Desktop/eYantra/task4/4A/Model/3.png')
    ret, arena = cap.read()
    cv.imshow("frame", arena)
    h, w, _ = arena.shape

    # width = 1080
    # height = int(width * (h / w))
    # arena = cv.resize(arena, (width, height), interpolation=cv.INTER_LINEAR)

    os.makedirs(output_directory, exist_ok=True)
    i=0
    for coords in coordinates_list:
        x1, y1, x2, y2 = coords
            # x1, y1, x2, y2 = coords

        x2, y1, x1, y2 = int(x1), int(y1), int(x2), int(y2)

        cropped_image = arena[y1:y2, x1:x2]
        print(cropped_image.shape)
        # cv.imshow("frame", cropped_image)
        #     # classify_event(cropped_image)
        # cropped_image = cv.resize(cropped_image, (200, 200))  # Specify the desired width and height
        #     # cropped_image = cv.flip(cropped_image, flipCode=0)  
        # cropped_image = cv.rotate(cropped_image, cv.ROTATE_180)
        # cropped_image = cv.rotate(cropped_image, cv.ROTATE_90_CLOCKWISE)

        # # Display the resized image
        # cropped_image= cv.resize(cropped_image, (224, 224),interpolation=cv.INTER_CUBIC )
        # cv.imshow("Resized Frame", cropped_image)
        # # Display or save the original and noisy images
        # key = cv.waitKey(0)
        # filename = f"event_{i + 1}.jpg"
        # i=i+1
        #     # Define the complete file path
        # file_path = os.path.join(output_directory, filename)

        #     # Save the cropped image to the specified path
        # cv.imwrite(file_path, cropped_image)
        # event_list.append(file_path)
        # if cv.waitKey(0) & 0xFF == ord('q'):
        #     cv.destroyAllWindows()
        #     break
    break
cap.release()
cv.destroyAllWindows()   

# Crop the image


# Save the cropped image to a file (optional)
# cv.imwrite('cropped_image.jpg', cropped_image)
