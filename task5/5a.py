import socket
from time import sleep
import signal		
import sys		
import numpy 
import time
import cv2 as cv 
import csv



ip = "192.168.213.55"     #Enter IP address of laptop after connecting it to WIFI hotspot

arena_path = "./public_test_cases/aruco_0.png"  # Path of generated arena image

aruco_type = cv.aruco.DICT_4X4_1000

arucoDict = cv.aruco.getPredefinedDictionary(aruco_type)

arucoParams = cv.aruco.DetectorParameters()

cap = cv.VideoCapture(2)

cap.set(cv.CAP_PROP_FRAME_WIDTH, 1920)
cap.set(cv.CAP_PROP_FRAME_HEIGHT, 1080)

path_arrays = {
'path_array_61': [11 ],
'path_array_62': [1, 3, 21],
'path_array_63': [1, 3, 2, 31],
'path_array_64': [2, 2, 31],
'path_array_65': [2, 2, 2, 52],
'path_array_12': [3, 21],
'path_array_13': [3, 2, 31],
'path_array_14': [3, 3, 1, 41],
'path_array_15': [3, 2, 3, 1,52],
'path_array_16': [3, 3, 3, 62],
'path_array_21': [3, 3, 2, 3, 2, 13],
'path_array_23': [3, 2, 3, 3, 33],
'path_array_24': [3, 2, 3, 2, 3, 43],
'path_array_25': [3, 2, 3, 2, 51],
'path_array_26': [1, 2, 63],
'path_array_31': [1,1,2,3,13],
'path_array_32': [1,1,1,2,21],
'path_array_34': [3,3,2,3,43],
'path_array_35': [3,3,2,51],
'path_array_36': [1, 2, 2,63],
'path_array_41': [1, 1, 3, 13],
'path_array_43': [32],
'path_array_42': [1, 23],
'path_array_45': [3, 3, 51],
'path_array_46': [1, 1, 3, 62],
'path_array_51': [2, 2, 1, 2, 3, 13 ],
'path_array_53': [1, 3,33],
'path_array_52': [2, 1, 3, 23],
'path_array_54': [1, 2, 3, 43],
'path_array_56': [2, 2, 2, 2, 62],
'path_aruco_61': [23,21],
'path_aruco_62': [23,24,22,25,26,27,28],
'path_aruco_63': [23,21,20,19,32,31],
'path_aruco_64': [23,24,22,49,30,34],
'path_aruco_65': [23,24,22,49,50,51,52,53,54,48],
'path_aruco_12': [21,20,19,28],
'path_aruco_13': [21,20,19,32,31],
'path_aruco_14': [21,20,19,27,26,25,49,50,34],
'path_aruco_15': [21,20,19,33,34,50,51,52,53,54,48],
'path_aruco_16': [21,20,19,27,26,25,22,24,23],
'path_aruco_21': [29,11,9,12,30,31,32,33,34,50,40,22,24,21],
'path_aruco_23': [29,11,9,12,8,36,37,38,35,32,31],
'path_aruco_24': [29,11,9,12,8,36,37,38,35,39,40,42,42,51,50,34],
'path_aruco_25': [29,11,9,12,8,36,37,38,35,39,40,42,42,51,52,53,54],
'path_aruco_26': [29,13,14,15,16,17,18,19,20,21,23],
'path_aruco_31': [30,12,9,11,29,28,27,26,25,22,24,21],
'path_aruco_32': [30,12,8,36,37,38,35,28],
'path_aruco_34': [30,12,8,36,37,38,35,39,40,41,42,51,50,34],
'path_aruco_35': [30,12,8,36,37,38,35,39,40,41,42,51,52,53,54],
'path_aruco_36': [30,12,9,11,13,14,15,16,17,18,19,20,21,23],
'path_aruco_41': [34,33,27,26,25,22,24,21],
'path_aruco_43': [34,33,32,31],
'path_aruco_42': [34,44,28],
'path_aruco_45': [34,33,39,40,41,42,51,52,53,54],
'path_aruco_46': [34,33,27,26,25,22,24,23],
'path_aruco_51': [48,47,46,45,44,43,10,8,12,9,11,29,28,27,26,25,22,24,21],
'path_aruco_53': [48,47,46,45,44,43,10,36,37,38,35,32,31],
'path_aruco_52': [48,47,46,45,44,43,10,8,12,30,31,32,28],
'path_aruco_54': [48,47,46,45,44,43,10,36,37,38,35,39,40,42,42,51,50,34],
'path_aruco_56': [48,47,46,45,44,43,10,8,12,9,11,13,14,15,16,17,18,19,20,21,23]
}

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
        # print(f"The bot with id {bot_id} hasnt been read")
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

    width = 1080
    height = int(width * (h / w))
    img = cv.resize(img, (width, height), interpolation=cv.INTER_LINEAR)
    # cv.imshow("Image", img)

    # frame = cv.imread(arena_path)
    # img = cv.resize(frame, (700, 700),interpolation=cv.INTER_CUBIC)
    corners, ids, rejected = cv.aruco.detectMarkers(img, arucoDict, parameters=arucoParams)

    detected_markers, id_centers = aruco_display(corners, ids, rejected, img)
    neighbour = closest_marker(id_centers, 100, img)


    cv.imshow("Image", detected_markers)
    if cv.waitKey(1) & 0xFF == ord('q'):
        cap.release()
        cv.destroyAllWindows() 
    return neighbour

###################################################################################################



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
    # print("fuck4")

    while cap.isOpened():
        # print("fuck")
        location=liveLocation()
        data=path[index]
        # print(location)
        # print(data["ar_id1"])
        if location==data:
            print("reached")
            
            Tracker(data,lat_lon)
            index=index+1
            

def main():
    events = []  # Initialize an empty array to store the first characters
    
    with open("./list.txt", 'r') as file:
        for _ in range(2):  # Read only the first two lines
            line = file.readline()
            if line:
                first_character = line[0]
                events.append(first_character)
    aru1='path_aruco_6'+events[0]
    aru2='path_aruco_'+events[0]+events[1]
    aru3='path_aruco_'+events[1]+'6'

    path=aru1+aru2+aru3
    path_array1='path_array_6'+events[0]
    path_array2='path_array_'+events[0]+events[1]
    path_array3='path_array_'+events[1]+'6'
    path_array=path_arrays[path_array1]+path_arrays[path_array2]+path_arrays[path_array3]
    while len(path_array) < 22:
        path_array.append(0)
    print(path_array)
    counter=0
    # Print the NumPy array with column names
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind((ip, 8002))
        s.listen()
        conn, addr = s.accept()
        with conn:
            print(f"Connected by {addr}")
            while True:
                data = conn.recv(1024)
                print(counter)
                print(data)
                conn.sendall(str.encode(str(path_array[counter])))
                counter += 1
                sleep(1)
                if counter == 20:
                    s.close()
                    break
    

    print("Data sent success")
    loop(path)
    print("Data sent success")
        

if __name__ == "__main__":
    main()

        
