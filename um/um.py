import re


def main():
    print(count(input("Text: ")))


def count(s):

    if match := re.search(r"\bum|Um|UM\b",re.IGNORECASE):
        contador = len(match)
        return contador


if __name__ == "__main__":
    main()
