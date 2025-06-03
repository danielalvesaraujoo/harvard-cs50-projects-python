import re


def main():
    print(parse(input("HTML: ")))


def parse(s):

    if matches := re.search(r"https?://www.youtube.com/embed/([a-z0-9]+)",s, re.IGNORECASE):
        return matches.group()

if __name__ == "__main__":
    main()
