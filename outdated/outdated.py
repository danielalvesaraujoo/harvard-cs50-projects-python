def main():
    meses = [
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

    while True:
        try:
            data = input("Date: ").title()
        except ValueError:
            pass

        if "/" in data:
            mes, dia, ano = data.split("/")
            if mes.isalpha() or dia.isalpha() or ano.isalpha():
                pass
            elif int(mes) <= 12 and int(dia) <= 31:
                print(f"{int(ano):04}-{int(mes):02}-{int(dia):02}")
                break


        if "," in data:
            data = data.replace(",","")
            mes, dia, ano = data.split(" ")
            if mes in meses and int(dia) <= 31:
                print(f"{(ano):04}-{meses.index(mes)+1:02}-{int(dia):02}")
                break

main()

