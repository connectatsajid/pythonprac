import re

"""
    Regex Dot-Star and the Caret/Dollar Characters
"""

# ^ is used to match from the start of the string
beginsWithHelloRegex = re.compile(r"^Hello")
# mo = beginsWithHelloRegex.search("Hello there!")
mo = beginsWithHelloRegex.search('He said "Hello!"')
if mo is not None:
    print(mo.group())
else:
    print("No match found")

# $ is used to match from the end of the string
endsWithWorldRegex = re.compile(r"world!$")
mo = endsWithWorldRegex.search("Hello world!")
if mo is not None:
    print(mo.group())

# Using both ^ and $ search for the entire pattern
allDigitsRegex = re.compile(r"^\d+$")
# mo = allDigitsRegex.search("23924028935")
mo = allDigitsRegex.search("The digit is 23924028935")
if mo is not None:
    print(mo.group())
else:
    print("Match not found")

# . Any character but a newline
atRegex = re.compile(r".{1,2}at")
print(atRegex.findall("The cat in the hat sat on the flat mat."))

# .* means match anything
nameRegex = re.compile(r"First Name: (.*) Last Name: (.*)")
print(nameRegex.findall("First Name: Al Last Name: Sweigart"))

# non greedy match
serve = "<To serve humans> for dinner.>"
nonGreedy = re.compile(r"<(.*?)>")
print(nonGreedy.findall(serve))
prime = "Serve the public trust.\nProtect the innocent.\nUphold the law."
# Dot only matches up to new line
# dotStar = re.compile(r".*")
# To make dot match everything
dotStar = re.compile(r".*", re.DOTALL)
print(dotStar.search(prime))
