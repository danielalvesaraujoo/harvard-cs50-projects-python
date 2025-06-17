from seasons import main
from seasons import verifica_data

def main():
    test_verifica_data()

def test_verifica_data():
    assert verifica_data("1991-12-24") == ("1991","12","24")
    assert verifica_data("Dezembro 24, 1991") == None
    assert verifica_data("1991-15-24") == None
    assert verifica_data("1991-10-35") == None
