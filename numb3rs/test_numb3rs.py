import pytest
from numb3rs import validate

def main():
    test_1()


def  test_1():
    assert validate(r"1.1.1.1") == True


if __name__ == "__main__":
    main()
