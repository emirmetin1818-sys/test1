from src.tariff import calc_fee

def test_ac1_off_peak_and_peak():
    assert calc_fee(10.0, 23) == 3.20
    assert calc_fee(10.0, 14) == 4.00
