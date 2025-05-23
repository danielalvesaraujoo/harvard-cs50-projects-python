def main():
    name = input("What's yout name? ")
    hello(name)

def hello(to="world"):
    print("hello,",to)

if __name__ == "__main__":
    main()
