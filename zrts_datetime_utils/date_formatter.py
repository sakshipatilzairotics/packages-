from datetime import datetime

def get_current_date():
    return datetime.now().date()

def format_datetime():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")