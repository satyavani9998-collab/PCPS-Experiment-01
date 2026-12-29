def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32

c = float(input("Enter temperature in Celsius: "))

print("The temperature in Fahrenheit is:",
      celsius_to_fahrenheit(c))
