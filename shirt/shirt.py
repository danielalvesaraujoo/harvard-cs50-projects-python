import sys

def main():
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

    extensao1 = sys.argv[1].lower().rsplit('.', 1)[-1]
    extensao2 = sys.argv[2].lower().rsplit('.', 1)[-1]

    if extensao1 not in ("jpeg", "jpg", "png") or extensao2 not in ("jpeg", "jpg", "png"):
        sys.exit("Invalid Input")
    if extensao1 != extensao2:
        sys.exit("Input and output have different extensions")

    try:
       with Image.open(sys.argv[1]) as imgE:
           imgE = imgE.fit(image: Image, size: tuple[int, int], method: int = Resampling.BICUBIC, bleed: float = 0.0, centering: tuple[float, float] = (0.5, 0.5))

           with Image.open(sys.argv[2]) as imgS:



    except FileNotFoundError:
        sys.exit(f"Could not reader {caminho}")
main()
