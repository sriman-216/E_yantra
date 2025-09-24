import numpy as np

def main():
    # Get the data from the user
    input_data = """23 23 2 1
                    24 24 2 1
                    22 23 2 1
                    49 49 3 1
                    34 34 2 1
                    33 33 1 1
                    35 39 3 1
                    38 38 2 1
                    37 37 2 1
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

    # Split the input data into lines and extract values
    lines = input_data.split('\n')
    data_list = [line.split() for line in lines]
    # Convert the list to a NumPy array with named fields
    my_array=[]
    # Print the NumPy array with column names
    for data in data_list:
        new_object = {
            "ar_id1":data[0],
            "ar_id2":data[1],
            "direct":data[2],
            "geoloc":data[3]
        }
        my_array.append(new_object)
    print(my_array[5]["direct"])

if __name__ == "__main__":
    main()
