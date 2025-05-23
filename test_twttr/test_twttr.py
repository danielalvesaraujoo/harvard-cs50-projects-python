from import pytest
from test_twttr.twttr import shorten

def test_shorten():
    assert shorten("daniel") == "dnl"
