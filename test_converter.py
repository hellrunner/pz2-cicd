from converter import celsius_to_fahrenheit, fahrenheit_to_celsius


def test_water_boils():
    assert celsius_to_fahrenheit(100) == 212


def test_water_freezes():
    assert fahrenheit_to_celsius(32) == 0
