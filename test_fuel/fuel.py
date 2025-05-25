#Exercicio Fuel Gauge
def main():

    percentual = convert(input("Insira a fração: "))
    medidor = gauge(percentual)
    print(medidor)

def convert(fraction):
    while True:
        try:
            x, y = fraction.strip().split("/")
            x = int(x)
            y = int(y)

            percentual = round((x/y)*100)
            if y==0 or x>y:
                raise ValueError
            else:
                return percentual
                break

        except (ZeroDivisionError):
            #print("ZeroDivisionError")
            pass
        except (ValueError):
            #print("ValueError")
            pass


def gauge(percentage):
    if percentage <= 1:
        return "E"
    elif percentage >= 99:
        return "F"
    else:
        return f"{percentage}%"

if __name__ == "__main__":
    main()

