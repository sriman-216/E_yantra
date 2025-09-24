import numpy as np
import time
import cv2 as cv       # OpenCV Library

ARUCO_DICT = {
	"DICT_4X4_50": cv.aruco.DICT_4X4_50,
	"DICT_4X4_100": cv.aruco.DICT_4X4_100,
	"DICT_4X4_250": cv.aruco.DICT_4X4_250,
	"DICT_4X4_1000": cv.aruco.DICT_4X4_1000
}


def aruco_display(corners, ids, rejected, image):
	if len(corners) > 0:
		
		ids = ids.flatten()
		center_array = []
		
		for (markerCorner, markerID) in zip(corners, ids):
			
			corners = markerCorner.reshape((4, 2))
			(topLeft, topRight, bottomRight, bottomLeft) = corners
			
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
			
	return image



arena_path = "/home/sriman/Desktop/eYantra/task4/4b/aruco/WhatsApp Image 2024-01-03 at 6.12.54 PM.jpeg"            # Path of generated arena image


aruco_type = "DICT_4X4_1000"

arucoDict = cv.aruco.getPredefinedDictionary(ARUCO_DICT[aruco_type])

arucoParams = cv.aruco.DetectorParameters()



cap = cv.VideoCapture(2)

cap.set(cv.CAP_PROP_FRAME_WIDTH, 1920)
cap.set(cv.CAP_PROP_FRAME_HEIGHT, 1080)


while cap.isOpened():
	ret, img = cap.read()
	h, w, _ = img.shape

	width = 1080
	height = int(width*(h/w))
	img = cv.resize(img, (width, height), interpolation=cv.INTER_LINEAR)
	# frame = cv.imread(arena_path)
	# img = cv.resize(frame, (700, 700),interpolation=cv.INTER_CUBIC)
	corners, ids, rejected = cv.aruco.detectMarkers(img, arucoDict, parameters=arucoParams)

	detected_markers = aruco_display(corners, ids, rejected, img)

	cv.imshow("Image", detected_markers)
	# cv.imshow("Image", img)

	key = cv.waitKey(1) & 0xFF
	if key == ord("q"):
	    break

cv.destroyAllWindows()
cap.release()
ret, img = cap.read()
