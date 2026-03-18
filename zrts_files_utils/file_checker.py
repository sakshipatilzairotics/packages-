import os

def file_exists(filename):
    return os.path.exists(filename)

def create_folder(folder_name):
    if not os.path.exists(folder_name):
        os.makedirs(folder_name)
        return "Folder created"
    else:
        return "Folder already exists"