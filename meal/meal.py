def main():
    print("Entrou main")
    time = input("What time is it? ")
    convert(time)

def convert(time):
    hours, minutes = time.split(":")

    minutesformatado = (int(minutes)*100)/60
    print("minutesformatado: "+minutesformatado)


if __name__ == "__main__":
    main()
