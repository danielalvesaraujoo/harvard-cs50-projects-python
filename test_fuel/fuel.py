#Exercicio Fuel Gauge
def main():
    while True:
        try:
            percentual = convert(input("Insira a fração: "))
            #print("Convert: ",percentual)
            medidor = gauge(percentual)
            #print("Gauge: ",medidor)
            print(medidor)
            break
        except (ZeroDivisionError):
            pass
        except (ValueError):
            pass

def convert(fraction):
    while True:
        try:
            x, y = fraction.strip().split("/")
            x = int(x)
            y = int(y)

            if y==0:
                raise ZeroDivisionError
            if x>y:
                raise ValueError

            return round((x/y)*100)

        except (ZeroDivisionError):
            raise ZeroDivisionError
        except (ValueError):
            raise ValueError


def gauge(percentage):
    if percentage <= 1:
        return "E"
    elif percentage >= 99:
        return "F"
    else:
        return f"{percentage}%"

if __name__ == "__main__":
    main()

