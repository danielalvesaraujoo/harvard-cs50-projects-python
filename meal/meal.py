def main():
    print("Entrou main")
    time = input("What time is it? ")
    convert(time)

def convert(time):
    hours, minutes = time.split(":")
    print(hours)
    print(minutes)
    minutesformatado = str(int(int(minutes)*100/60))
    print(minutesformatado)
    print(hours+":"+minutesformatado)


if __name__ == "__main__":
    main()
