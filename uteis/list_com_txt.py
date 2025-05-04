from helpers import get_words, save_counts

"""
def main():
    counts = {}
    words = get_words("address.txt")
    lowercase_words = [word.lower() for word in words if len(word) > 4]

    for word in lowercase_words:
        if word in counts:
            counts[word] += 1
        else:
            counts[word] = 1

    save_counts(counts)
"""
#Faz a mesma coisa do código anterior, porém em menos linhas
def main():
    words = get_words("address.txt")
    lowercase_words = [word.lower() for word in words if len(word) > 4]
    counts = {word: words.count(word) for word in lowercase_words}
    save_counts(counts)


main()


