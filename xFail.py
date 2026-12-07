import pytest
def div(a, b):
    return a / b

@pytest.mark.xfail(reason="Division by zero is not allowed")
def test_div():
    assert div(10, 0) == 0

@pytest.mark.xfail(reason="known bug: subtraction result is incorrect")
def test_sub():
    assert 10 - 5 == 2