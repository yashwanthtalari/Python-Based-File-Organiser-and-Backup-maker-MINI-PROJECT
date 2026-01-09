import os
import shutil
from config import FILE_TYPES
from utils.logger import log

def organize_files(directory):
    if not os.path.exists(directory):
        log("Directory does not exist.")
        return

    for file in os.listdir(directory):
        file_path = os.path.join(directory, file)

        if os.path.isfile(file_path):
            ext = os.path.splitext(file)[1].lower()

            moved = False
            for folder, extensions in FILE_TYPES.items():
                if ext in extensions:
                    target_folder = os.path.join(directory, folder)
                    os.makedirs(target_folder, exist_ok=True)
                    shutil.move(file_path, target_folder)
                    log(f"Moved {file} → {folder}")
                    moved = True
                    break

            if not moved:
                other = os.path.join(directory, "Others")
                os.makedirs(other, exist_ok=True)
                shutil.move(file_path, other)
                log(f"Moved {file} → Others")
