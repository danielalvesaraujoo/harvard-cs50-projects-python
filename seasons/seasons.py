from datetime import date
import re
import sys
import inflect
p = inflect.engine()

def main():
    nascimento = input("Data de Nascimento: ")
    try:
        ano, mes, dia = verifica_data(nascimento)

    except:
        sys.exit("Invalid Date")

    data_nascimento = date(int(ano), int(mes), int(dia))
    data_hoje = date.today()
    qtde_dias = data_hoje - data_nascimento
    total_minutos = qtde_dias.days * 24 * 60

    print(p.number_to_words(total_minutos, andword="").capitalize() + " minutes")

def verifica_data(nascimento):
    if re.search(r"^[0-9]{4}-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])$",nascimento):
        ano, mes, dia = nascimento.split("-")
        return ano, mes, dia

if __name__ == "__main__":
    main()
