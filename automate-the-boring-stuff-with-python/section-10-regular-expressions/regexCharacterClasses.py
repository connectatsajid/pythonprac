import re

"""
    Regex Character Classes and the findall() Method
"""

# phoneRegex = re.compile(r"\d\d\d-\d\d\d-\d\d\d\d")
phoneRegex = re.compile(r"(\d\d\d)-(\d\d\d-\d\d\d\d)")
print(phoneRegex.findall("Cell: 415-555-9999 Work: 212-555-0000"))

lyrics = "12 drummers, 11 pipers, 10 lords, 9 ladies, 8 maids, \
7 swans, 6 geese, 5 rings, 4 birds, 3 hens, 2 doves, 1 partridge"
xmasRegex = re.compile(r"\d+\s\w+")
match = xmasRegex.findall(lyrics)
print(match)

# Character Classes: Make your own
vowelRegex = re.compile(r"[aeiouAEIOU]")
print(vowelRegex.findall("Robocop eats baby food."))
doubleVowelRegex = re.compile(r"[aeiouAEIOU]{2}")
print(doubleVowelRegex.findall("Robocop eats baby food."))

# Negative character classes
vowelRegex = re.compile(r"[^aeiouAEIOU]")
print(vowelRegex.findall("Robocop eats baby food."))
