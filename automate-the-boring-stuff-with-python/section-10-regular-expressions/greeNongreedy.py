import re

"""
Greedy and non greedy patterns matching
"""
batRegex = re.compile(r"Bat(wo)?man")
# mo = batRegex.search("The adventures of Batman and Batwoman")
mo = batRegex.search("The adventures of Batwoman")
if mo is not None:
    print(mo.group())

phoneRegex = re.compile(r"(\d\d\d-)?\d\d\d-\d\d\d\d")
# mo = phoneRegex.search("My phone number is 415-555-1234. Call me tomorrow.")
mo = phoneRegex.search("My phone number is 555-1234. Call me tomorrow.")
if mo is not None:
    print(mo.group())

regex = re.compile(r"\+\*\?")
mo = regex.search("I learned abouth +*? regex syntax.")
if mo is not None:
    print(mo.group())

haRegex = re.compile(r"(Ha){3}")
mo = haRegex.search('He said "HaHaHa"')
if mo is not None:
    print(mo.group())

phoneRegex = re.compile(r"((\d\d\d-)?\d\d\d-\d\d\d\d(,)?){3}")
mo = phoneRegex.search("My numbers are 415-555-1234,555-4242,212-555-0000")
if mo is not None:
    print(mo.group())

# digitRegex = re.compile(r"(\d){3,5}") # default greedy match
digitRegex = re.compile(
    r"(\d){3,5}?"
)  # non-greedy match, with '?' Matching at lower end range
mo = digitRegex.search("1234567890")
if mo is not None:
    print(mo.group())
