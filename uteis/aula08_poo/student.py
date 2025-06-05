def main():
    name, house = get_student()
    printf(f"{name} from {house}")

def get_student():
    name = input("Name: ")
    house = input("House: ")
    return name, house


if __name__ == "__main__":
    main()
