def main():
    mes_extenso = [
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
            data = input("Date: ").strip().replace("/"," ").replace(",","")
            print(data)
            mes, dia, ano = data.split(" ")

            print("mes: ",mes)
            print("dia: ",dia)
            print("ano: ",ano)

            print(int(dia))
            if int(dia) > 31:
                raise ValueError

            print("len: ", len(mes))

            if len(mes) > 2:
                if mes not in mes_extenso:
                    print("Mês não existe!")
                    raise ValueError

            #print(mes_extenso.index(mes))

           # data = f"{int(ano):04}"+"-"+f"{int(mes):02}"+"-"+f"{int(dia):02}"
            #print(data)
            break

        except ValueError:
            pass


main()
