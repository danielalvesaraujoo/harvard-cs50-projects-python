#import re
from email_validator import validate_email

email = input("What's your email? ").strip()
print(email-validator_address(email))

def email_validator_address(email):
    try:
        valid = email_validator_address(email)
        return True, valid.email
    except EmailNotValidError as e:
        return False, str(e)
"""
email = input("What's your email? ").strip()

if re.search(r"^\w+@\w+\.(edu|com|net)$", email, re.IGNORECASE):
    print("Valid")
else:
    print("Invalid")
"""

