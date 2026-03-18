from datetime import datetime

def get_current_time():
    return datetime.now().time()

def get_hour():
    return datetime.now().hour