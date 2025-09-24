import cv2
import glob
import numpy as np
import os

# Load images
os.environ['QT_QPA_PLATFORM'] = 'xcb'
images = [cv2.imread(file) for file in glob.glob('/home/sriman/Desktop/eYantra/task5/cal/*.jpg')]
images = [cv2.resize(img, (1080, 600)) for img in images]

# Define object points (assuming an 8x8 chessboard pattern)
objp = np.zeros((7 * 7, 3), np.float32)
objp[:, :2] = np.mgrid[0:7, 0:7].T.reshape(-1, 2)

# Arrays to store object points and image points
objpoints = []  # 3D points in real world space
imgpoints = []  # 2D points in image plane

# Iterate through images and find chessboard corners
for img in images:
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    cv2.imshow('img', gray)
    cv2.waitKey(500)
    ret, corners = cv2.findChessboardCorners(gray, (7, 7), cv2.CALIB_CB_ADAPTIVE_THRESH + cv2.CALIB_CB_NORMALIZE_IMAGE)

    # ret, corners = cv2.findChessboardCorners(gray, (8, 8), None)

    if ret== True:
        print("fuck")
        objpoints.append(objp)
        imgpoints.append(corners)

# Perform camera calibration
ret, cameraMatrix, distCoeffs, rvecs, tvecs = cv2.calibrateCamera(objpoints, imgpoints, gray.shape[::-1], None, None)

# Check the result
if ret:
    print("Calibration successful.")
else:
    print("Calibration failed.")
