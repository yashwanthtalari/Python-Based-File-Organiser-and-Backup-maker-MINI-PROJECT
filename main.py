from organizer.organizer import organize_files
from backup.backup import create_backup

def main():
    print("\n1. Organize Files")
    print("2. Create Backup")
    choice = input("Choose option (1/2): ")

    if choice == "1":
        path = input("Enter directory to organize: ")
        organize_files(path)

    elif choice == "2":
        source = input("Enter directory to backup: ")
        backup = input("Enter backup destination folder: ")
        create_backup(source, backup)

    else:
        print("Invalid choice")

if __name__ == "__main__":
    main()
