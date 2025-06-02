import re

def main():
    code = input("Hexadecimal color code: ")

    pattern = r"#"
    match = re.seratch(pattern, code)
    if match:
        print(f"Valid. Match with {match.group()}")
    else:
        print("Invalid.")

main()
