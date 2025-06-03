import re

def main():
    print(validate(input("IPv4 Address: ")))


def validate(ip):
    pattern = r"^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$"

    match = re.search(pattern, ip)
    if match:
        print("Valid.")
    else:
        print("Invalid.")


if __name__ == "__main__":
    main()
