import unittest
import os
import shutil
from organizer.organizer import organize_files
from backup.backup import create_backup


class TestFileManager(unittest.TestCase):

    def setUp(self):
        """Create a temporary test directory before each test"""
        self.test_dir = "test_env"
        self.backup_dir = "test_backup"

        os.makedirs(self.test_dir, exist_ok=True)
        os.makedirs(self.backup_dir, exist_ok=True)

        # Create sample files
        with open(os.path.join(self.test_dir, "image.jpg"), "w") as f:
            f.write("test")
        with open(os.path.join(self.test_dir, "doc.pdf"), "w") as f:
            f.write("test")
        with open(os.path.join(self.test_dir, "song.mp3"), "w") as f:
            f.write("test")
        with open(os.path.join(self.test_dir, "unknown.xyz"), "w") as f:
            f.write("test")

    def tearDown(self):
        """Remove test directories after each test"""
        shutil.rmtree(self.test_dir, ignore_errors=True)
        shutil.rmtree(self.backup_dir, ignore_errors=True)

    # ---------------- FILE ORGANIZER TESTS ---------------- #

    def test_organize_images(self):
        organize_files(self.test_dir)
        self.assertTrue(os.path.exists(os.path.join(self.test_dir, "Images", "image.jpg")))

    def test_organize_documents(self):
        organize_files(self.test_dir)
        self.assertTrue(os.path.exists(os.path.join(self.test_dir, "Documents", "doc.pdf")))

    def test_organize_music(self):
        organize_files(self.test_dir)
        self.assertTrue(os.path.exists(os.path.join(self.test_dir, "Music", "song.mp3")))

    def test_unknown_file_goes_to_others(self):
        organize_files(self.test_dir)
        self.assertTrue(os.path.exists(os.path.join(self.test_dir, "Others", "unknown.xyz")))

    # ---------------- BACKUP TESTS ---------------- #

    def test_backup_creation(self):
        create_backup(self.test_dir, self.backup_dir)

        backups = os.listdir(self.backup_dir)
        self.assertTrue(len(backups) > 0)

    def test_backup_contains_files(self):
        create_backup(self.test_dir, self.backup_dir)
        backup_folder = os.listdir(self.backup_dir)[0]

        backup_path = os.path.join(self.backup_dir, backup_folder)
        self.assertTrue(os.path.exists(os.path.join(backup_path, "image.jpg")))


if __name__ == "__main__":
    unittest.main()
