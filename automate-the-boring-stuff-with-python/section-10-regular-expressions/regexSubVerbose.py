import re

"""
    Regex sub() Method and Verbose Mode
"""

# The sub() method
namesRegex = re.compile(r"Agent \w+")
# print(namesRegex.findall("Agent Alice gave the secret documents to Agent Bob."))
print(namesRegex.sub("REDACTED", "Agent Alice gave the secret documents to Agent Bob."))

# The sub() method: part of the group
namesRegex = re.compile(r"Agent (\w)\w*")
# print(namesRegex.findall("Agent Alice gave the secret documents to Agent Bob."))
print(
    namesRegex.sub(
        r"Agent \1****", "Agent Alice gave the secret documents to Agent Bob."
    )
)

# The verbose Mode: More readable, even add commetns to explain each line function
phoneRegex = re.compile(
    r"""\d\d\d # area code
-   # first dash
\d\d\d  # first 3 digits
- # second dash
\d\d\d\d # last 4 digits""",
    re.VERBOSE,
)
print(phoneRegex.findall("My phone number is 415-555-1234. Call me tomorrow."))
