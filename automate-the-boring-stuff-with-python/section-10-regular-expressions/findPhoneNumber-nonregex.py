def isPhoneNumber(text):  # 415-555-
    # check US/CAN style phone numbers
    if len(text) != 12:  #  not phone number-sized
        return False
    for i in range(0, 3):
        if not text[i].isdecimal():
            return False  # no area code
    if text[3] != "-":
        return False  # missing dash
    for i in range(4, 7):
        if not text[i].isdecimal():
            return False  # no first 3 digits
    if text[7] != "-":
        return False  # missing second dash
    for i in range(8, 12):
        if not text[i].isdecimal():
            return False  # missing last 4 digits
    return True


# print(isPhoneNumber(text="455-323-4343"))
# print(isPhoneNumber(text="514-213-0000"))

message = "Call me 415-555-1011 tomorrow, or at 415-555-9999 for my office."
foundNumber = False
for i in range(len(message)):
    chunk = message[i : i + 12]
    if isPhoneNumber(chunk):
        print("Phone number found:", chunk)
        foundNumber = True

if not foundNumber:
    print("Couldn't find any phone numbers.")
