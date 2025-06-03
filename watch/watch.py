import re


def main():
    print(parse(input("HTML: ")))


def parse(s):


    if re.search(r"<iframe(.)*><\/iframe>",s):
        if match := re.search(r"(http(s)*:\/\/(www\.)*youtube\.com\/embed\/)([a-zA-Z0-9]+)",s):
            split = match.groups()
            return "https://youtu.be/"+ split[3]

if __name__ == "__main__":
    main()


"""

<iframe width="560" height="315" src="https://www.youtube.com/embed/xvFZjo5PgG0" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>


<iframe src="http://www.youtube.com/embed/xvFZjo5PgG0"></iframe>
"""
