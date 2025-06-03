import re


def main():
    print(parse(input("HTML: ")))


def parse(s):

    if matches := re.search(r"<iframe(.)*><\/iframe>",s):
        return matches.group()

if __name__ == "__main__":
    main()
