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
            mes, dia, ano = input("Date: ").split("/")
            print(f"mes: {mes:02}")
            print(f"dia: {dia:02}")
            print(f"ano: {ano:04}")

            print(f"data:YYYY-MM-DD")
            break

        except ValueError:
            pass


main()
