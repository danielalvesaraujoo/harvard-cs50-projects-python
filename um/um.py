import re


def main():
    print(count(input("Text: ")))


def count(s):

    match = re.search(r"\bum|Um|UM\b",re.IGNORECASE)
    if match:


if __name__ == "__main__":
    main()
