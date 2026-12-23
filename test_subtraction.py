from subtraction import subtract

def test_subtract():
    assert subtract(8, 3) == 5

def test_subtract_zero():
    assert subtract(8, 0) == 8