file_path = './list.txt'  # Replace with the path to your text file

try:
    events = []  # Initialize an empty array to store the first characters
    
    with open(file_path, 'r') as file:
        for _ in range(2):  # Read only the first two lines
            line = file.readline()
            if line:
                first_character = line[0]
                events.append(first_character)
   
    
    print("First characters stored in the array:", events)
except FileNotFoundError:
    print(f"File '{file_path}' not found.")
except Exception as e:
    print(f"An error occurred while reading the file: {e}")
