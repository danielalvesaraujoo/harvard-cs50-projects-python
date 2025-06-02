import re

def main():
    print(validate(input("IPv4 Address: ")))


def validate(ip):
    pattern = r"^[0-2]{1}[0-5]{1}[0-5]{1}.[0-9]{1,3}.[0-9]{1,3}.[0-9]{1,3}$"

    match = re.search(pattern, ip)
    if match:
        print("Valid.")
    else:
        print("Invalid.")


if __name__ == "__main__":
    main()
