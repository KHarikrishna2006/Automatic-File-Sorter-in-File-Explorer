import os
import shutil

# Define the path to the directory containing files to sort
path = r"C:/Users/alexf/OneDrive/Documents/Python Tutorials/"

# List all files and folders in the path
file_name = os.listdir(path)

# Names of target folders to create
folder_names = ['csv files', 'image files', 'text files']

# Create target folders if they do not exist
for loop in range(0, 3):
    if not os.path.exists(path + folder_names[loop]):
        # print(path + folder_names[loop])
        os.makedirs(path + folder_names[loop])

# Sort files into their respective folders based on file extensions
for file in file_name:
    if ".csv" in file and not os.path.exists(path + "csv files/" + file):
        shutil.move(path + file, path + "csv files/" + file)
    elif ".png" in file and not os.path.exists(path + "image files/" + file):
        shutil.move(path + file, path + "image files/" + file)
    elif ".txt" in file and not os.path.exists(path + "text files/" + file):
        shutil.move(path + file, path + "text files/" + file)
