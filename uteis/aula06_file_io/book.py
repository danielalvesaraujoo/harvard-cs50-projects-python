def main():
    with open("alice.txt", "r") as f:
        contents = f.readlines()

    chapter1 =  contents[53:]
    print(contents)

main()
