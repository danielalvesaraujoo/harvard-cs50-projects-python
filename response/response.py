from validator_collection import validators, checkers, errors

email = input("What's your email address? ").strip()
print(email_validator_address(email))

def email_validator_address(email):
    try:
        valid = email_validator_address(email)
        return True, valid.email
    except EmailNotValidError as e:
        return False, str(e)
