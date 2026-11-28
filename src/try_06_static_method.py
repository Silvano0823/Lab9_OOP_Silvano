# Try It 6: Static Methods - TemperatureConverter
class TemperatureConverter:
    @staticmethod
    def celsius_to_fahrenheit(celsius):
        return (celsius * 9 / 5) + 32


celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = TemperatureConverter.celsius_to_fahrenheit(celsius)
print(f"{celsius}\u00b0C = {fahrenheit}\u00b0F")