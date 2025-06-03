import re


def main():
    print(parse(input("HTML: ")))


def parse(s):


    if matches := re.search(r"<iframe(.)*><\/iframe>",s):
        url_pattern = re.search()"(http)(s)*:\/\/(www\.)*youtube\.com\/embed\/([a-zA-Z0-9]+)",s)
        if url_pattern:
            return "https://yout.be/"+matches.group(2)

if __name__ == "__main__":
    main()
