
from sys import platform
import numpy as np
import subprocess
import shutil
import ast
import sys
import os
import cv2 as cv

# Additional Imports
'''
You can import your required libraries here

'''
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

list = []

def main():
    path = '/home/sriman/Desktop/eYantra/task4/4A/Model/eventcrops/'

# Loop through event_x images (assuming filenames like "event_1.jpg", "event_2.jpg", ..., "event_5.jpg")
    
    # image_filename = f"event_{i}.jpg"
    # image_path = path+image_filename
    image_path='/home/sriman/Desktop/eYantra/task4/4A/Model/eventcrops/event_5.jpg'
    
    # Check if the file exists
    if os.path.exists(image_path):
        event=classify_event(image_path)
        img = cv.imread(image_path)
        cv.imshow(event, img)
        cv.waitKey(0)
        cv.destroyAllWindows()
    else:
        print(f"Image not found: {image_path}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print('Interrupted')
        if os.path.exists('events'):
            shutil.rmtree('events')
        sys.exit()
    cv.destroyAllWindows() 
###################################################################################################
###################################################################################################

