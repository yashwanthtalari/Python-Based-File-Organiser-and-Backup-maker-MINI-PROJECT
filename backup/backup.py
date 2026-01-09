import shutil
import os
from datetime import datetime
from utils.logger import log

def create_backup(source_dir, backup_root):
    if not os.path.exists(source_dir):
        log("Source directory does not exist.")
        return

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_name = f"backup_{timestamp}"
    backup_path = os.path.join(backup_root, backup_name)

    shutil.copytree(source_dir, backup_path)
    log(f"Backup created at {backup_path}")
