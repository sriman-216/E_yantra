
import numpy as np
import time
import cv2 as cv       # OpenCV Library

def aruco_display(image,x1,y1,x2,y): 
    topRight = (int(topRight[0]), int(topRight[1]))
    bottomRight = (int(bottomRight[0]), int(bottomRight[1]))
    bottomLeft = (int(bottomLeft[0]), int(bottomLeft[1]))
    topLeft = (int(topLeft[0]), int(topLeft[1]))

    cv.line(image, topLeft, topRight, (0, 255, 0), 2)
    cv.line(image, topRight, bottomRight, (0, 255, 0), 2)
    cv.line(image, bottomRight, bottomLeft, (0, 255, 0), 2)
    cv.line(image, bottomLeft, topLeft, (0, 255, 0), 2)
			
    cX = int((topLeft[0] + bottomRight[0]) / 2.0)
    cY = int((topLeft[1] + bottomRight[1]) / 2.0)
    cv.circle(image, (cX, cY), 4, (0, 0, 255), -1)
    center_array
			
    cv.putText(image, str(markerID),(topLeft[0], topLeft[1] - 10), cv.FONT_HERSHEY_SIMPLEX,
    	0.5, (0, 255, 0), 2)
    print("[Inference] ArUco marker ID: {}".format(markerID))