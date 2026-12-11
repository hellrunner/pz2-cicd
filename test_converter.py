from converter import celsius_to_fahrenheit, fahrenheit_to_celsius


def test_water_boils():
    assert celsius_to_fahrenheit(100) == 212


def test_water_freezes():
    assert fahrenheit_to_celsius(32) == 0


def test_celsius_to_kelvin():
    from converter import celsius_to_kelvin
    assert celsius_to_kelvin(0) == 273.15
