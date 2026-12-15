
import pytest
from converter import convert_temperature


def test_celsius_conversion():
    result = convert_temperature(25, "C")
    assert result["Fahrenheit"] == 77.0
    assert result["Kelvin"] == 298.15


def test_fahrenheit_conversion():
    result = convert_temperature(98.6, "F")
    assert result["Celsius"] == 37.0


def test_kelvin_conversion():
    result = convert_temperature(300, "K")
    assert result["Celsius"] == 26.85


def test_invalid_unit():
    with pytest.raises(ValueError):
        convert_temperature(25, "X")


def test_below_absolute_zero():
    with pytest.raises(ValueError):
        convert_temperature(-300, "C")
