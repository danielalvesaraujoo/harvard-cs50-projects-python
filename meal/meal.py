def main():
    print("Entrou main")
    time = input("What time is it? ")
    convert(time)

    x=time
    if x >= 7 and x <= 8:
        print("breakfast time")
    elif x >= 7 and x <= 8:
        print("lunch time")
    elif x >= 7 and x <= 8:
        print("dinner time")

def convert(time):
    hours, minutes = time.split(":")
    minutesformatado = str(int(int(minutes)*100/60))

    x=int(hours)
    if x >= 7 and x <= 8:
        print("breakfast time")
    elif x >= 7 and x <= 8:
        print("lunch time")
    elif x >= 7 and x <= 8:
        print("dinner time")

    return(hours+":"+minutesformatado)


if __name__ == "__main__":
    main()
