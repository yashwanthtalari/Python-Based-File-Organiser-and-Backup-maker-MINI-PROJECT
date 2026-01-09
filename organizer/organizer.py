import os
import shutil
import platform
from datetime import datetime

def get_file_date(path):
    """
    Returns datetime object based on OS.
    Windows: creation time
    Others: modified time
    """
    if platform.system() == "Windows":
        timestamp = os.path.getctime(path)
    else:
        timestamp = os.path.getmtime(path)

    return datetime.fromtimestamp(timestamp)

def organize_files(directory):
    if not os.path.exists(directory):
        print("Directory does not exist.")
        return

    for file in os.listdir(directory):
        file_path = os.path.join(directory, file)

        # Only organize Python files
        if os.path.isfile(file_path) and file.endswith(".py"):
            file_date = get_file_date(file_path)

            year = str(file_date.year)
            month = file_date.strftime("%B")

            target_dir = os.path.join(directory, year, month)
            os.makedirs(target_dir, exist_ok=True)

            shutil.move(file_path, os.path.join(target_dir, file))
            print(f"Moved {file} → {year}/{month}")

    print("Organization complete.")
