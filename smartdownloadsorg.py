import os # to interact with system os
import shutil # high level file operations
from pathlib import Path #path: tool for file locations
downloads=Path.home()/"Downloads" # finds user profile folder C:\Users\ & attaches downloads
categories={
    "Images":[".gif",".jpg",".jpeg",".png"],
    "Documents":[".pdf",".docx",".txt",".xlsx"],
    "Audio":[".mp3",".wav"],
    "Videos":[".mp4",".mkv"],
    "Archives":[".zip",".rar"]
}
for file in downloads.iterdir():
    if file.is_dir() or file.name==Path(__file__).name:
        continue
    ext=file.suffix.lower()
    for folder_name ,extensions in categories.items():
        if ext in extensions:
            dest_folder=downloads/folder_name
            dest_folder.mkdir(exist_ok=True)
            shutil.move(str(file),str(dest_folder/file.name))
            print(f"moved {file.name}->{folder_name}")
            break
print("All done!")