'''
*****************************************************************************************
*
*        		===============================================
*           		Geo Guide (GG) Theme (eYRC 2023-24)
*        		===============================================
*
*  This script is to implement Task 4A of Geo Guide (GG) Theme (eYRC 2023-24).
*  
*  This software is made available on an "AS IS WHERE IS BASIS".
*  Licensee/end user indemnifies and will keep e-Yantra indemnified from
*  any and all claim(s) that emanate from the use of the Software or 
*  breach of the terms of this agreement.
*
*****************************************************************************************
'''

# Team ID:			[ Team-ID ]
# Author List:		[ Names of team members worked on this file separated by Comma: Name1, Name2, ... ]
# Filename:			task_4a.py


####################### IMPORT MODULES #######################
                               
import cv2 as cv
import numpy as np
import os
import torch
import torch.nn as nn
from PIL import Image
import torch.nn.functional as F
from torchvision import datasets, models, transforms
import pathlib
import warnings
##############################################################



################# ADD UTILITY FUNCTIONS HERE #################

"""
You are allowed to add any number of functions to this code.
"""

##############################################################
# DECLARING VARIABLES (DO NOT CHANGE/REMOVE THESE VARIABLES)

detected_list = []
numbering_list = []
img_name_list = []
event_list = []

Classes= ['combat','destroyedbuilding','fire','humanitarianaid','militaryvehicles','empty']  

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
output_directory = "eventcrops/"

# Fire
# Destroyed Buildings
# Humanitarian Aid and rehabilitation
# Military Vehicles
# Combat

priorityOrder = [fire, destroyed_building, rehab, military_vehicles, combat]

# def find_camera_index():
#     # Iterate through camera indices from 0 to 9 (you can adjust the range if needed)
#     for i in range(1,100):
#         cap = cv.VideoCapture(i)
#         if i!=2:
#             if cap.isOpened():
#                 print(f"Webcam found at index {i}.")
#                 cap.release()  # Release the camera capture
#                 return i

#     # print("Webcam not found.")
#     # return None

# webcam_index = int(find_camera_index())

cap = cv.VideoCapture(2)
cap.set(cv.CAP_PROP_FRAME_WIDTH, 1920)
cap.set(cv.CAP_PROP_FRAME_HEIGHT, 1080)
coordinates_list = [
    (1358,225,1264,309),
    (1000,206,912,290),
     (988,716,904,801),
    (772,700,686,790),
    (578,220,496,300)
]
    # (500,252,410,343),
    # (729,762,650,840),
    # (952,225,852,321),
    # (950,770,870,850),
    # (1322,244,1226,338)

def classify_event(image_path):
    with warnings.catch_warnings():
        warnings.filterwarnings("ignore", category=UserWarning)
        model = models.resnet18(pretrained=False)
        num_ftrs = model.fc.in_features
        model.fc = nn.Linear(num_ftrs, 6)
        model.load_state_dict(torch.load('/home/sriman/Desktop/eYantra/trained_model152_1.pth', map_location='cpu'))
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

def event_identification():
    while cap.isOpened():
        ret, arena = cap.read()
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
            filename = f"event_{i + 1}.jpg"
            i=i+1
            # Define the complete file path
            file_path = os.path.join(output_directory, filename)

            cv.imwrite(file_path, cropped_image)
            event_list.append(file_path)

        return(event_list)
    


def task_4a_return():
    identified_labels = []  
    event_list = event_identification()
##############	ADD YOUR CODE HERE	##############
    for img_index in range(0,5):
        arena = event_list[img_index]
        detected_event = classify_event(arena)
        # print((img_index + 1), detected_event)
        new_object = {
                chr(ord('A') + img_index): detected_event,
            }
        identified_labels.append(new_object)
        detected_list.append(detected_event)
    return identified_labels
##################################################
###############	Main Function	#################
if __name__ == "__main__":

    identified_labels = task_4a_return()
    print(identified_labels)
    print(detected_list)
    print(priorityOrder)

    with open('./list.txt', 'w') as file:
        for i in range(5):  # Assuming you want to iterate from 0 to 3
            if priorityOrder[i] in detected_list:
                file.write(str(5 - detected_list.index(priorityOrder[i])) + '\n')  # Writing i+1 to the file and adding a newline character

    while cap.isOpened():
        ret, arena = cap.read()
        h, w, _ = arena.shape
        i=0
        
        for coords in coordinates_list:
            x1, y1, x2, y2 = coords
            x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)
            if(detected_list[i]!='empty'):
                arena = cv.rectangle(arena, (x1+5, y1-5), (x2-5, y2+5), (0, 255, 0), 5)
            
                arena = cv.putText(arena, detected_list[i], (x2, y1 -5),
                        cv.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 3,cv.LINE_AA)
            i=i+1
        cv.namedWindow('frame', cv.WINDOW_NORMAL)  # WINDOW_NORMAL allows resizing
        cv.imshow("frame", arena)
        cv.resizeWindow('frame', 720,960 )
        if cv.waitKey(1) & 0xFF == ord('q'):
            cap.release()
            cv.destroyAllWindows() 
            break