import os
from datetime import datetime

def create_folder(folder_path):
    """
    Create folder if it does not exist
    """
    os.makedirs(folder_path, exist_ok=True)

def get_current_timestamp():
    """
    Return current timestamp
    """
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def print_section(title):
    """
    Print formatted section title
    """
    print("\n" + "=" * 50)
    print(title)
    print("=" * 50)

def save_text_file(file_path, content):
    """
    Save text content to file
    """
    with open(file_path, "w", encoding="utf-8") as file:
        file.write(content)

def calculate_percentage(value1, value2):
    """
    Calculate percentage difference
    """
    if value2 == 0:
        return 0

    return ((value1 - value2) / value2) * 100