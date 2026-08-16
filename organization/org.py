import os
import shutil
from pathlib import Path

h = Path.home()
(h / "spam").mkdir(exist_ok=True)
# with open(h / "spam/file1.txt", "w", encoding="utf-8") as file:
#     file.write("Hello")

# Copy a file from the first arg
shutil.copy(h / "spam/file1.txt", h / "spam/file2.txt")

# Copies a folder at the path source along with all of its files and subfolders to the folder at the path destination
# shutil.copytree(path1,path2)

# Moving files from path1 to path2
# shutil.move(src,destination)

# List files and subfolders
print(os.listdir(h))

# List of Path objects in a folder
print("***List of Path objects***")
print(list(h.iterdir()))
