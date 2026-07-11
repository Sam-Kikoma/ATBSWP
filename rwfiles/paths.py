import os
from pathlib import Path

my_files = ["accounts.txt", "details.csv", "invite.docx"]
for filename in my_files:
    print(Path(r"/dev/ATBSWP/rwfiles/test", filename))

# Combining paths
print(Path("spam") / "bacon" / "eggs")

# Pwd
print(Path.cwd())
os.chdir("../../Web/animations")
print(Path.cwd())
print(Path.home())

# mkdir
# os.makedirs(f"{Path.home()}/dev/ATBSWP/rwfiles/TestDir")

# Only creates one dir
# Path(f"{Path.home()}/dev/ATBSWP/rwfiles/TestDirTwo").mkdir()

# Parts of a filepath
dev_path = Path.home() / "dev/ATBSWP/rwfiles/paths.py"
print("Anchor: ", dev_path.anchor)
print("Parent: ", dev_path.parent)
print("Name: ", dev_path.name)
print("Stem: ", dev_path.stem)
print("Suffix: ", dev_path.suffix)

# File sizes and timestamps
# print(dev_path.stat())

# Find files using glob patterns
other_path = Path.home() / "dev/ATBSWP/regex"
for name in other_path.glob("*.py"):
    print(name)

# Read and write files
rw_path = Path.home() / "dev/ATBSWP/rwfiles/test.txt"
rw_path.write_text("Hello, world!")
print(rw_path.read_text())

# Open file object, call read() or write() then close
rw_path.open("w", encoding="UTF-8")
rw_path.write_text("This is some new text that I've written.\nSome newline action")


rw_path.open(encoding="UTF-8")
print(rw_path.read_text())

with open(rw_path, "w", encoding="UTF-8") as file_obj:
    file_obj.write(
        "Opening and closing using with.\nWith creates a context manager that manages resources."
    )
with open(rw_path, "r", encoding="UTF-8") as file_obj:
    print(file_obj.read())
