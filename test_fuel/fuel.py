#Exercicio Fuel Gauge
def main():

    percentual = entrada()
    print(percentual)

def entrada():
    while True:
        try:
            x, y = input("Insira a fração: ").strip().split("/")
            x = int(x)
            y = int(y)

            resultado = round((x/y)*100)

            if y==0 or x>y:
                raise ValueError

            if resultado <= 1:
                return "E"
            elif resultado >= 99:
                return "F"
            else:
                return f"{resultado}%"

        except (ZeroDivisionError):
            #print("ZeroDivisionError")
            pass
        except (ValueError):
            #print("ValueError")
            pass

if __name__ == "__main__":
    main()

