import calc


def test_calc_positif():
    assert calc.calc(2, 4) == 6


def test_calc_negatif():
    assert calc.calc(-2, -3) == -5


def test_calc_nol():
    assert calc.calc(0, 0) == 0
