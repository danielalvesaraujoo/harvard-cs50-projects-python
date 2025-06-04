from validator_collection import validators, checkers, errors

def main():
    email = input("What's your email address? ").strip()
    print(email_validator_address(email))

def email_validator_address(email):
    try:
        email_address = validators.email(email)
        return "Valid"
    except errors.EmptyValueError:
        return "Invalid"
    except errors.InvalidEmailError:
        return "Invalid"

if __name__ == "__main__":
    main()

