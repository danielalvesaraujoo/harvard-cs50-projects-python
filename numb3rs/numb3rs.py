import re

def main():
    print(validate(input("IPv4 Address: ")))


def validate(ip):
    pattern = r"^[0-9]{1,3}.[0-9]{1,3}.[0-9]{1,3}.[0-9]{1,3}$"

    match = re.search(pattern, ip)
    if match:
        numero_ip = ip.split(".")
        for number in numero_ip:
            if int(number) < 0 or int(number) > 255:
                return False
            else:
                return True
    else:
        return False



if __name__ == "__main__":
    main()
