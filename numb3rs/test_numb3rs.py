from numb3rs import validate

def main():
    test_formato()


def  test_formato():
    assert validate(r"1.1.1.1") == True


if __name__ == "__main__":
    main()
