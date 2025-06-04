import re

def main():
    print(convert(input("Hours: ")))


def convert(s):

    match = re.search(r"^(([0-9][0-2]*):*([0-5][0-9])*) ([A-P]M) to (([0-9][0-2]*):*([0-5][0-9])*) ([A-P]M)$",s)
    if match:
        grupos = match.groups()
        if int(grupos[1]) > 12 or int(grupos[5]) > 12:
            raise ValueError
        primera_hora = formato_24(grupos[1],grupos[2],grupos[3])
        segunda_hora = formato_24(grupos[5],grupos[6],grupos[7])
        return primera_hora + " to " + segunda_hora
    else:
        raise ValueError

def formato_24(horas, minutos, am_pm):
    if am_pm == "PM":
        if int(horas) == 12:
            nova_hora = 12
        else:
            nova_hora = int(horas)+12
    else:
        if int(horas) == 12:
            nova_hora = 0
        else:
            nova_hora = int(horas)

    if minutos == None:
        novo_minuto = ":00"
        novo_horario = f"{nova_hora:02}" + novo_minuto
    else:
        novo_horario = f"{nova_hora:02}" + ":" + minutos

    return novo_horario


if __name__ == "__main__":
    main()


# 9:00 AM to 5:00 PM
