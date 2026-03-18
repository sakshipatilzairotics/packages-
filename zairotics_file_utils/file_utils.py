import os
             # READ FILE
def read_file(file_path):
    try:
        with open(file_path, "r") as file:
            return file.read()
    except FileNotFoundError:
        return "File not found."
    

            # WRITE FILE
def write_file(file_path, content):
    with open(file_path, "w") as file:
        file.write(content)
    return "File written successfully."


            # CHECK FILE
def file_exists(file_path):
    return os.path.exists(file_path)


             # CREATE DIR
def create_directory(directory_name):
    if not os.path.exists(directory_name):
        os.makedirs(directory_name)
        return "Directory created."
    else:
        return "Directory already exists."