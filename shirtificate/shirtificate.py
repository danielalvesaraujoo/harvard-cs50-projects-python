from fpdf import FPDF


class PDF():
    def __init__(self, nome):
        self._pdf = FPDF()
        self._pdf.add_page()
        self._pdf.set_font("helvetica", "B", 50)
        self._pdf.cell(0, 40, "CS50 Shirtificate", align="C")
        self._pdf.image("shirtificate.png", x=15, y=80, w=180)
        self._pdf.set_text_color(255,255,255)
        self._pdf.text(43,150,text=f"{nome} took CS50")

    def save(self, nome):
        self._pdf.output(nome)

nome = input("Nome: ")
pdf = PDF(nome)
pdf.save("shirtificate.pdf")
