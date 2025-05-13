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
            mes, dia, ano = data.split(" ")

            #print("mes: ",mes)
            #print("dia: ",dia)
            #print("ano: ",ano)

            if int(dia) == 0 or int(dia) > 31:
                #print("Dia não existe!")
                raise ValueError

            if len(mes) > 2:
                if mes not in mes_extenso:
                    #print("Mês não existe!")
                    raise ValueError
            else:
                mes = f"{int(mes):02}"



            #print(f"{int(ano):04}"+"-"+"mes"+"-"+f"{int(dia):02}")
            print(f"{int(ano):04}",mes,f"{int(dia):02}",sep="-")
            #print(data)
            break

        except ValueError:
            pass


main()
