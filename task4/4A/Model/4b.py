import socket
from time import sleep
import signal		
import sys		
import numpy 
import time
import cv2 as cv 
import csv


arena_path = "./public_test_cases/aruco_0.png"  # Path of generated arena image

aruco_type = cv.aruco.DICT_4X4_1000

arucoDict = cv.aruco.getPredefinedDictionary(aruco_type)

arucoParams = cv.aruco.DetectorParameters()

# cap = cv.VideoCapture(2)
def find_camera_index():
    # Iterate through camera indices from 0 to 9 (you can adjust the range if needed)
    for i in range(1,100):
        cap = cv.VideoCapture(i)
        
        # Check if the camera is opened successfully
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


###################################################################################################

def read_csv(csv_name):
    lat_lon = {}

    # opens the csv file (lat_lon.csv)
    with open(csv_name, 'r', newline='') as file:
        reader = csv.reader(file)

        # Reads the rows present in csv file
        for row in reader:
            ar_id = row[0]
            lat = row[1]
            lon = row[2]
            lat_lon[ar_id] = [lat, lon]

    return lat_lon

def write_csv(loc, csv_name):
    
    with open(csv_name, 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["lat", "lon"])
        writer.writerow(loc)

def Tracker(ar_id, lat_lon):
    # typecasting ar_id to match the datatype of lat_lon dictionary keys
    ar_id = str(ar_id)
    # finding the lat, lon with the id
    if ar_id in lat_lon:
        lat, lon = lat_lon[ar_id]
        write_csv([lat,lon],"/home/sriman/Desktop/eYantra/task4/4b/live_data.csv")             
        return [lat, lon]
    else:
        return None

###################################################################################################
def Adisplay(corners, ids, rejected, image):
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

    return closest_marker["id"]

def liveLocation():
    ret, img = cap.read()
    h, w, _ = img.shape
    img = cv.resize(img, (1920,1080), interpolation=cv.INTER_LINEAR)
    width = 1080
    height = int(width * (h / w))
    # cv.imshow("Image", img)

    # frame = cv.imread(arena_path)
    # img = cv.resize(frame, (700, 700),interpolation=cv.INTER_CUBIC)
    corners, ids, rejected = cv.aruco.detectMarkers(img, arucoDict, parameters=arucoParams)

    detected_markers, id_centers = aruco_display(corners, ids, rejected, img)
    neighbour = closest_marker(id_centers, 6, img)

    cv.namedWindow('Image', cv.WINDOW_NORMAL)  # WINDOW_NORMAL allows resizing
    cv.imshow("Image", detected_markers)
    cv.resizeWindow('Image', 1080,height )  
    key = cv.waitKey(1) & 0xFF
    return neighbour

###################################################################################################

def signal_handler(sig, frame):
    print('Clean-up !')
    cleanup()
    sys.exit(0)

def cleanup():
    s.close()
    print("cleanup done")

def writeData(direction,conn):
    data = conn.recv(1024)
    print(direction)
    print(data)
    conn.sendall(str.encode(str(direction)))

###################################################################################################
   

def loop(path):
    direction = 1
    location=0
    index=0
    lat_lon = read_csv('/home/sriman/Desktop/eYantra/task4/4b/lat_long.csv')
    print("fuck4")

    while cap.isOpened():
        # print("fuck")
        location=liveLocation()
        data=path[index]
        # print(location)
        # print(data["ar_id1"])
        if location==data["ar_id1"] or location==data["ar_id2"]:
            print("reached")
            if data["geoloc"]==1:
                Tracker(data["ar_id1"],lat_lon)
            index=index+1
            

def main():

    input_data = """23 23 2 1
                    24 2 2 1
                    22 24 2 1
                    49 50 3 1
                    34 34 1 1
                    33 33 1 1
                    35 39 3 1
                    38 38 2 1
                    37 37 3 1
                    36 36 3 1
                    8 8 2 1
                    12 12 2 1
                    9 9 2 1
                    11 11 3 1
                    29 29 2 1
                    28 28 2 1
                    27 27 2 1
                    26 26 2 1
                    25 25 1 1
                    22 22 2 1
                    24 24 2 1
                    23 23 2 1"""
    
    lines = input_data.split('\n')
    data_list = [line.split() for line in lines]

    path=[]
    # Print the NumPy array with column names
    for data in data_list:
        new_object = {
            "ar_id1":int(data[0]),
            "ar_id2":int(data[1]),
            "direct":int(data[2]),
            "geoloc":int(data[3]),
            "reached":0
        }
        path.append(new_object)
    # with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    #     s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    #     print("fuck")
    #     s.bind((ip, 8002))
    #     s.listen()
    #     conn, addr = s.accept()
    #     with conn:
    #         print("fuck1")

    loop(path)
        
    print("WORKED")

if __name__ == "__main__":
    main()

        
