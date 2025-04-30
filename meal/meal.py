def main():
    time = input("What time is it? ")
    timeconvertida = convert(time)


    if timeconvertida >= 7.00 and timeconvertida <= 8.00:
        print("breakfast time")
    elif timeconvertida >= 12.00 and timeconvertida <= 13.00:
        print("lunch time")
    elif timeconvertida >= 18.00 and timeconvertida <= 19.00:
        print("dinner time")

def convert(time):
    hours, minutes = time.split(":")
    minutesformatado = str(int(int(minutes)*100/60))
    return (int(hours)+int(minutesformatado))


if __name__ == "__main__":
    main()
