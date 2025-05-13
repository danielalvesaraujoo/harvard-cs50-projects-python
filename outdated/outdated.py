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
            data = input("Date: ").replace("/"," ").replace(",","").title()

            if not "/" in data or not "," in data:
                raise ValueError

            mes, dia, ano = data.split(" ")

            #print("mes: ",mes)
            #print("dia: ",dia)
            #print("ano: ",ano)

            if int(dia) == 0 or int(dia) > 31:
                #print("Dia não existe!")
                raise ValueError

            if len(mes) > 2:
                if mes in mes_extenso:
                    print(f"{int(ano):04}-{mes_extenso.index(mes)+1:02}-{int(dia):02}")
                    break
                else:
                    raise ValueError
            else:
                if (int(mes) == 0 or int(mes) > 12):
                    raise ValueError
                else:
                    print(f"{int(ano):04}-{int(mes):02}-{int(dia):02}")
                    break

        except ValueError:
            pass


main()
