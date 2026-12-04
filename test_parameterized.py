import pytest


def is_even(n):
    return n%2==0



@pytest.mark.parametrize("n,expected", [
    (2, True),
    (3, False),
    (4, True),
    (17, False),
    (0, True),
    (-2, True)])
def test_is_even_with_even_number(n, expected):
    assert is_even(n) == expected

# add number and answer in the parameterized test    