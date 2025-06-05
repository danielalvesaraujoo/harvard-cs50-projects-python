def main():
    name = get_name()
    house = get_house()
    printf(f"{name} from {house}")

def get_name():
    name = input("Name: ")
    house = input("House: ")
