def main():
    print("Entrou main")
    time = input("What time is it? ")
    timeconvertida = convert(time)


    if timeconvertida >= 7.0 and timeconvertida <= 8.0:
        print("breakfast time")
    elif timeconvertida >= 12.0 and timeconvertida <= 13.0:
        print("lunch time")
    elif timeconvertida >= 18.0 and timeconvertida <= 19.0:
        print("dinner time")

def convert(time):
    hours, minutes = time.split(":")
    minutesformatado = str(int(int(minutes)*100/60))
    return (int(hours)+int(minutesformatado))


if __name__ == "__main__":
    main()
