from um import count
import pytest

def main():
    test_erro()
    test_correto()

def test_erro():
    with pytest.raises(ValueError):
        convert("9 AM - 9 PM")
    with pytest.raises(ValueError):
        convert("9:00 AM - 9:00 PM")
    with pytest.raises(ValueError):
        convert("13 PM to 17 PM")
    with pytest.raises(ValueError):
        convert("09:60 AM to 09:60 PM")


def test_correto():
    assert count("um") == 1
    assert count("um?") == 1
    assert count("Um, thanks for the album.") == 1
    assert count("Um, thanks, um...") == 2








