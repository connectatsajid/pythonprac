import os
from pathlib import Path

for folderName, subfolders, filenames in os.walk(Path.home() / "Downloads"):
    print("The folder is " + folderName)
    print("The subfolders in " + folderName + " are: " + str(subfolders))
    print("The filenames in " + folderName + " are: " + str(filenames))
