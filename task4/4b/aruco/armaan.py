import cv2 as cv
from cv2 import aruco
import numpy as np

ARUCO_DICT = {
	"DICT_4X4_50": cv.aruco.DICT_4X4_50,
	"DICT_4X4_100": cv.aruco.DICT_4X4_100,
	"DICT_4X4_250": cv.aruco.DICT_4X4_250,
	"DICT_4X4_1000": cv.aruco.DICT_4X4_1000
}
def detect_aruco_center(image_path):
    # Read the image
    image = cv.imread(image_path)

    # Convert the image to grayscale
    gray = cv.cvtColor(image, cv.COLOR_BGR2GRAY)

    # Define the ArUco dictionary and parameters
    aruco_type = "DICT_4X4_1000"

    arucoDict = cv.aruco.getPredefinedDictionary(ARUCO_DICT[aruco_type])

    arucoParams = cv.aruco.DetectorParameters()
    # Detect markers
    corners, ids, rejected = cv.aruco.detectMarkers(image, arucoDict, parameters=arucoParams)

    # Iterate through detected markers
    for i in range(len(ids)):
        # Calculate the center of the marker
        center_x = int(np.mean(corners[i][:, 0, 0]))
        center_y = int(np.mean(corners[i][:, 0, 1]))

        # Draw a circle at the center
        cv.circle(image, (center_x, center_y), 5, (0, 255, 0), -1)

    # Display the image with markers and centers
    cv.imshow("ArUco Markers with Centers", image)
    cv.waitKey(0)
    cv.destroyAllWindows()


# Example usage
detect_aruco_center("/home/sriman/Desktop/eYantra/task4/4b/aruco/WhatsApp Image 2024-01-03 at 6.12.54 PM.jpeg")