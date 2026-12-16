from algorithms.horner import horner 

def test_cubic():
    assert horner ([-5, 4, -3, 2], 2) == 7

def test_quadratic():
    assert horner ([1,2,3],2) == 17

def test_constant():
    assert horner ([5], 10) == 5

def test_zero_coefficients():
    assert horner ([0, 0, 1], 3) == 9

def test_zero_input ():
    assert horner ([1, 2, 3], 0) == 1