'''
User Login System
Evan Blanton
February 23rd, 2026
Requests a username and password from the user
'''

import sys

login_info: dict = {"username": "password",
                    "admin": "secure",
                    "guest": "guest",
                    "SOh287dB": "sI!*(@HD)"}
valid_username: bool = False
valid_password: bool = False
failed_attempts: int = 0
security_level: str

given_username: str = input("Enter username: ")
for username in login_info:
    if username == given_username:
        valid_username = True
if not valid_username:
    print("User not found. Exiting.")
    sys.exit()

while ((failed_attempts < 3) and (not valid_password)):
    given_password: str = input("Enter password: ")
    if login_info[given_username] == given_password:
            valid_password = True
    else:
        failed_attempts += 1
        print("Incorrect password.", 3 - failed_attempts, "tries remaining.")
if failed_attempts >= 3:
    print("Access Denied")
    sys.exit()

if given_username == "guest":
    security_level = "Guest access"
else:
    security_level = "Security Level 1"
    

print("Welcome,", given_username + '.', "You have", security_level + '.')