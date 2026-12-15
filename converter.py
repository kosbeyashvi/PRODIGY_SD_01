
def convert_temperature(temperature, unit):

    if unit == "C":
        celsius = temperature
        fahrenheit = (temperature * 9/5) + 32
        kelvin = temperature + 273.15

    elif unit == "F":
        celsius = (temperature - 32) * 5/9
        fahrenheit = temperature
        kelvin = celsius + 273.15

    elif unit == "K":
        celsius = temperature - 273.15
        fahrenheit = (celsius * 9/5) + 32
        kelvin = temperature

    else:
        raise ValueError("Invalid temperature unit.")

    if kelvin < 0:
        raise ValueError("Temperature cannot be below absolute zero.")

    return {
        "Celsius": round(celsius, 2),
        "Fahrenheit": round(fahrenheit, 2),
        "Kelvin": round(kelvin, 2)
    }
