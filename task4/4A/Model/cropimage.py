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

def classify_event(image_path):
    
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
    image = Image.open(image_path)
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
    for i in range(1,100):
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
coordinates_list = [
    (500,252,410,343),
    (729,762,650,840),
    (952,225,852,321),
    (950,770,870,850),
    (1322,244,1226,338)
]
event_list = []
Patharray=[]

output_directory = "eventcrops/"
def event_identification():
    while cap.isOpened():
        ret, arena = cap.read()
        h, w, _ = arena.shape
        # cv.namedWindow('frame', cv.WINDOW_NORMAL)  # WINDOW_NORMAL allows resizing
        # cv.imshow("frame", arena)
        # cv.resizeWindow('frame', 1080,720 )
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
            filename = f"event_{i + 1}.jpg"
            i=i+1
            # Define the complete file path
            file_path = os.path.join(output_directory, filename)

            cv.imwrite(file_path, cropped_image)
            event_list.append(file_path)

        return(event_list)
    
def classification(event_list):
    for img_index in range(0,5):
        arena = event_list[img_index]
        detected_event = classify_event(arena)
        print((img_index + 1), detected_event)
        if detected_event == combat:
            detected_list.append("combat")
        if detected_event == rehab:
            detected_list.append("rehab")
        if detected_event == military_vehicles:
            detected_list.append("militaryvehicles")
        if detected_event == fire:
            detected_list.append("fire")
        if detected_event == destroyed_building:
            detected_list.append("destroyedbuilding")
    
    return detected_list

def model(Patharray):
    for filename in Patharray:    
        if os.path.exists(filename):
            event=classify_event(filename)
            arena = cv.imread(filename)
            cv.imshow(event, arena)
            event_list.append(event)
            cv.destroyAllWindows()
        else:
            print(f"Image not found: {filename}")
    
    

if __name__ == "__main__":
    event_list = event_identification()
    detected_list = classification(event_list)
    print(detected_list)
    print("fuck")
    # detected_list=model(Patharray)
    while cap.isOpened():
        ret, arena = cap.read()
        h, w, _ = arena.shape
        i=0
        for coords in coordinates_list:
            x1, y1, x2, y2 = coords
            x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)
            arena = cv.rectangle(arena, (x1, y1), (x2, y2), (0, 255, 0), 2)
            # arena = cv.rectangle(arena, (x1, y1 - 20), (x1 + 20, y1), (0, 255, 0), -1)
            arena = cv.putText(arena, detected_list[i], (x1, y1 - 5),
                    cv.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 1)
            i=i+1

        arena = cv.rotate(arena, cv.ROTATE_180)
        arena = cv.rotate(arena, cv.ROTATE_90_CLOCKWISE)
        cv.namedWindow('frame', cv.WINDOW_NORMAL)  # WINDOW_NORMAL allows resizing
        cv.imshow("frame", arena)
        cv.resizeWindow('frame', 1080,720 )
        if cv.waitKey(1) & 0xFF == ord('q'):
            cap.release()
            cv.destroyAllWindows() 
            break
        # cv.resizeWindow('frame', 1080,720 )
# Crop the image


# Save the cropped image to a file (optional)
# cv.imwrite('cropped_image.jpg', cropped_image)
