#Exercicio Fuel Gauge
def main():

    percentual = entrada()
    gauge(percentual)
    print(percentual)

def entrada():
    while True:
        try:
            entrada = convert(input("Insira a fração: "))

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

def convert(fraction):
            x, y = fraction.strip().split("/")
            x = int(x)
            y = int(y)

            return

def gauge(percentage):

if __name__ == "__main__":
    main()

