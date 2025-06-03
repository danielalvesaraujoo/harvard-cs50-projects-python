import re

def main():
    print(validate(input("IPv4 Address: ")))


def validate(ip):
    pattern = r"^[0-9]{1,3}.[0-9]{1,3}.[0-9]{1,3}.[0-9]{1,3}$"

    match = re.search(pattern, ip)
    print()
    range = ip.split(".")
    for number in range:
        if int(number) < 0 or in(number) > 255:
            return False
        else:
            return True

    if match:
        print("Valid.")
    else:
        print("Invalid.")


if __name__ == "__main__":
    main()
