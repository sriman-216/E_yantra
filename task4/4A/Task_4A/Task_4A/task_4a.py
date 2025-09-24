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
# Load the image
# arena = cv.imread('/home/sriman/Desktop/eYantra/task4/4A/Model/use_3rd_2.png')
##############################################################


def find_camera_index():
    # Iterate through camera indices from 0 to 9 (you can adjust the range if needed)
    for i in range(1,100):
        cap = cv.VideoCapture(i)
        # Check if the camera is opened successfully
        if cap.isOpened():
            # print(f"Webcam found at index {i}.")
            cap.release()  # Release the camera capture
            return i

    # print("Webcam not found.")
    return None

webcam_index = int(find_camera_index())
cap = cv.VideoCapture(webcam_index)

cap.set(cv.CAP_PROP_FRAME_WIDTH, 1920)
cap.set(cv.CAP_PROP_FRAME_HEIGHT, 1080)                             

################# ADD UTILITY FUNCTIONS HERE #################

"""
You are allowed to add any number of functions to this code.
"""

##############################################################


def task_4a_return():
    """
    Purpose:
    ---
    Only for returning the final dictionary variable
    
    Arguments:
    ---
    You are not allowed to define any input arguments for this function. You can 
    return the dictionary from a user-defined function and just call the 
    function here

    Returns:
    ---
    `identified_labels` : { dictionary }
        dictionary containing the labels of the events detected
    """  

    identified_labels = {}  
    
##############	ADD YOUR CODE HERE	##############

##################################################
    return identified_labels


###############	Main Function	#################
if __name__ == "__main__":
    identified_labels = task_4a_return()
    print(identified_labels)