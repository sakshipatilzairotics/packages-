def write_file(filename, data):
    with open(filename, "w") as file:
        file.write(data)

def append_file(filename, data):
    with open(filename, "a") as file:
        file.write(data)