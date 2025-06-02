import re

def main():
    print(validate(input("IPv4 Address: ")))


def validate(ip):
    pattern = r"\d{3}.\d{3}.\d{3}.\d{3}"

    match = re.search(pattern, ip)
    if match:
        print(f"Valid. Match with {match.group()}")
    else:
        print("Invalid.")


if __name__ == "__main__":
    main()
