def convert(text):
    return text.replace(":)","🙂")

def main():
    text = input("Enter a text:")
    textformat = convert(text)
    print(textformat)

main()





