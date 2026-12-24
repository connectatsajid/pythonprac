import re

message = "Call me 415-555-1010 tomorrow, or at (515) 555-9999 for my office."

phoneNumberRegex = re.compile(r"(\b\d\d\d|\(\d\d\d\))(-?| ?)(\d\d\d-?\d\d\d\d)")
match = phoneNumberRegex.findall(message)
print(match)
if match:
    for m in match:
        m = m[0] + m[1] + m[2]
        print("Phone number found:", m)
else:
    print("Couldn't find any phone number.")
