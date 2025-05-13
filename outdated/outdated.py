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
            mes, dia, ano = input("Date:").split("/")
            print("mes: ",mes)
            print("dia: ",dia)
            print("ano: ",ano)
            
            print(f"data:YYYY-MM-DD")

        except ValueError:
            pass


main()
