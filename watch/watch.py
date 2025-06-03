import re


def main():
    print(parse(input("HTML: ")))


def parse(s):

    if matches := re.search(r"^https?://(?:www\.)?youtube\.com/([a-z0-9]+)",s, re.IGNORECASE):
        print(f"Username is: {matches.group(1)}")


if __name__ == "__main__":
    main()
