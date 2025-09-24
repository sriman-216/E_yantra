import numpy 
import time
import cv2 as cv  


def aruco_display(corners, ids, rejected, image):
    if len(corners) > 0:

        ids = ids.flatten()
        id_center_array = []
        for (markerCorner, markerID) in zip(corners, ids):
            corners = markerCorner.reshape((4, 2))
            (topLeft, topRight, bottomRight, bottomLeft) = corners

            topRight = (int(topRight[0]), int(topRight[1]))
            bottomRight = (int(bottomRight[0]), int(bottomRight[1]))
            bottomLeft = (int(bottomLeft[0]), int(bottomLeft[1]))
            topLeft = (int(topLeft[0]), int(topLeft[1]))

            cX = int((topLeft[0] + bottomRight[0]) / 2.0)
            cY = int((topLeft[1] + bottomRight[1]) / 2.0)
            
            cv.putText(image, str(markerID), (topLeft[0], topLeft[1] - 10), cv.FONT_HERSHEY_SIMPLEX,
                       0.5, (0, 255, 0), 2)
            new_object = {
                "id": markerID,
                "center": [cX, cY]
            }
            id_center_array.append(new_object)
        return image,  id_center_array

def distance(center1, center2):
    ans = ((center2[0] - center1[0]) ** 2 + (center2[1] - center1[1])**2)
    return ans

def closest_marker(id_centers, bot_id, image):
    bot_data = {}
    i = 0
    for data in id_centers:
        if data["id"] == bot_id:
            bot_data = data
            del id_centers[i]
            i = i + 1
            break
        i = i + 1
    if bot_data == {}:
        print(f"The bot with id {bot_id} hasnt been read")
        return
    closest_marker = id_centers[0]
    for data in id_centers:
        if data == id_centers[0]:
            continue
        if distance(bot_data["center"], closest_marker["center"]) > distance(bot_data["center"], data["center"]):
            closest_marker = data
            continue
    cv.circle(image, closest_marker["center"], 5, (255, 0, 0), -1)

    return closest_marker

arena_path = "./public_test_cases/aruco_0.png"  # Path of generated arena image

aruco_type = cv.aruco.DICT_4X4_1000

arucoDict = cv.aruco.getPredefinedDictionary(aruco_type)

arucoParams = cv.aruco.DetectorParameters()

cap = cv.VideoCapture(2)

cap.set(cv.CAP_PROP_FRAME_WIDTH, 1920)
cap.set(cv.CAP_PROP_FRAME_HEIGHT, 1080)

while cap.isOpened():
    ret, img = cap.read()
    h, w, _ = img.shape

    width = 1080
    height = int(width * (h / w))
    img = cv.resize(img, (width, height), interpolation=cv.INTER_LINEAR)
    # cv.imshow("Image", img)

    # frame = cv.imread(arena_path)
    # img = cv.resize(frame, (700, 700),interpolation=cv.INTER_CUBIC)
    corners, ids, rejected = cv.aruco.detectMarkers(img, arucoDict, parameters=arucoParams)

    detected_markers, id_centers = aruco_display(corners, ids, rejected, img)
    neighbour = closest_marker(id_centers, 6, img)


    cv.imshow("Image", detected_markers)
    key = cv.waitKey(1) & 0xFF
    if key == ord("q"):
        break

cv.destroyAllWindows()
cap.release()
ret, img = cap.read()