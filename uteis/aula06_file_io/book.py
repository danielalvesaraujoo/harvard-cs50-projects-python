def main():
    with open("alice.txt", "r") as f:
        contents = f.readlines()

    print(contents)

main()
