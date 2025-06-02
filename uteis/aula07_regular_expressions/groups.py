import re

locations = {"+1": "United States and Canada", "+62": "Indonesia", "+505": "Nicaragua"}

def main():

    pattern = r"\+\d{1,3} \d{3}-\d{3}-\d{4}"
    number = input("Numbere: ")

    match = re.search(pattern, code)
    if match:
        print(f"Valid.")
    else:
        print("Invalid.")

main()
