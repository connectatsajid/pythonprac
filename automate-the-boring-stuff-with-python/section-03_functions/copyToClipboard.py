import pyperclip as pc

name = input("Enter your name: ")

pc.copy(name)
print("Following text has been copied to the System Clipboard:", pc.paste(), sep="\n")
