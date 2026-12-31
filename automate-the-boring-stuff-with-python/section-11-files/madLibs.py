"""
    Create a Mad Libs program that reads in text files and lets the user add their own text anywhere the word ADJECTIVE, NOUN, ADVERB, or VERB appears in the text file. For example, a text file may look like this:
    The ADJECTIVE panda walked to the NOUN and then VERB. A nearby NOUN was
unaffected by these events.
"""

adj = input("Enter an adjective:\n")
noun1 = input("Enter a noun:\n")
verb = input("Enter a verb:\n")
noun2 = input("Enter a noun:\n")

text = f"The {adj} panda walked to the {noun1} and then {verb}. A nearby {noun2} was unaffected by these events.\n"

print(text)
with open("data/madLibs.txt", "a") as f:
    f.write(text)
