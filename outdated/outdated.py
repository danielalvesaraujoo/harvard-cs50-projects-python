def main():
    data_extenso = [
        "January",
        "February",
        "March",
        "April",
        "May",
        "June",
        "July",
        "August",
        "September",
        "October",
        "November",
        "December"
    ]

    ## MES / DIA / ANO
    while True:
        try:
            mes, dia, ano = input("Date: ").strip().split("/")
            print(f"mes: {int(mes):02}")
            print(f"dia: {int(dia):02}")
            print(f"ano: {int(ano):04}")

            data = f"{int(ano):04}"+"-"+f"{int(mes):02}"+"-"+f"{int(dia):02}"
            print(data)
            break

        except ValueError:
            pass


main()
