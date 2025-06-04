from validator_collection import validators, checkers, errors

email = input("What's your email address? ").strip()
print(email_validator_address(email))

def email_validator_address(email):
    try:
        email_address = validators.email(email)
        # Will raise an EmptyValueError
    except errors.EmptyValueError:
        # Handling logic goes here
    except errors.InvalidEmailError:
        # More handlign logic goes here
