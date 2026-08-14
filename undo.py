import shutil
from pathlib import Path

# Main Downloads directory
DOWNLOADS = Path.home() / "Downloads"

# Folders to check and restore files from
FOLDERS_TO_CLEAR = ["Images", "Documents", "Audio", "Videos", "Archives", "Others"]

restored_count = 0

for folder_name in FOLDERS_TO_CLEAR:
    category_folder = DOWNLOADS / folder_name

    # Check if the folder exists
    if category_folder.exists() and category_folder.is_dir():
        # Iterate over every file inside the category folder
        for file in category_folder.iterdir():
            if file.is_file():
                destination = DOWNLOADS / file.name

                # Move the file back to Downloads
                shutil.move(str(file), str(destination))
                print(f"Restored: {file.name} -> Downloads/")
                restored_count += 1

        # Delete the now-empty folder
        try:
            category_folder.rmdir()
            print(f"Removed empty folder: {folder_name}/")
        except OSError:
            print(f"Could not remove {folder_name}/ (folder might not be empty)")

print(f"\nFinished! Restored {restored_count} file(s) back to Downloads.")