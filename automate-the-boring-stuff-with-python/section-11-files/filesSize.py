import os

"""
    Print size for all files inside the folder
"""
totalsize = 0
folderPath = "/home/abuturab/Documents/"
for filename in os.listdir(folderPath):
    if not os.path.isfile(os.path.join(folderPath, filename)):
        continue
    totalsize = totalsize + os.path.getsize(os.path.join(folderPath, filename))

print("Folder Size (B):", totalsize)
