from helpers import get_words
save_counts
def main():
    counts = {}
    words = get_words("address.txt")
    for word in words:
        if word in counts:
            counts [word] += 1
        else:
            counts [word] == 1
    save_counts(counts)

main()


import csv
import re
def get_words(filename):
    with open(filename, "r") as f:
        contents = f.read()

    contents = " ".join(contents.split())
    contents = re.sub(r"[^\w\- ]", "", contents)
    contents = re.sub(r"\-\-", " ", contents)
    return contents.split()

def save_counts(counts):
    with open("counts.csv", "w") as f:
        writer = csv.writer(f)
        writer.writerow(["Word", "Count"])
        for word, count in sorted(counts.items(), key=lambda x: x[1], reverse=True):
            writer.writerow([word, count])
