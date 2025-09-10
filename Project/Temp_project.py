import numpy as np

# Conversion Functions
def celsius_to_other(celsius_temps):
    fahrenheit = celsius_temps * 9 / 5 + 32
    kelvin = celsius_temps + 273.15
    return fahrenheit, kelvin

def fahrenheit_to_other(fahrenheit_temps):
    celsius = (fahrenheit_temps - 32) * 5 / 9
    kelvin = celsius + 273.15
    return celsius, kelvin

def kelvin_to_other(kelvin_temps):
    celsius = kelvin_temps - 273.15
    fahrenheit = celsius * 9 / 5 + 32
    return celsius, fahrenheit

# Main Program
def main():
    print("🌡️ Temperature Converter with NumPy")
    print("Choose the scale of your input temperatures:")
    print("1. Celsius")
    print("2. Fahrenheit")
    print("3. Kelvin")

    try:
        choice = int(input("Enter your choice (1/2/3): "))
    except ValueError:
        print("❌ Invalid input! Please enter a number (1/2/3).")
        return

    if choice not in [1, 2, 3]:
        print("❌ Invalid choice! Please restart the program.")
        return

    input_temps = input("Enter a list of temperatures separated by spaces: ")
    try:
        temp_array = np.array(list(map(float, input_temps.split())))
    except ValueError:
        print("❌ Please enter valid numeric values for temperatures.")
        return

    # Apply conversions
    if choice == 1:
        fahrenheit, kelvin = celsius_to_other(temp_array)
        print("\n✅ Results:")
        print("Input Temperatures (Celsius):", temp_array)
        print("Converted to Fahrenheit:", fahrenheit)
        print("Converted to Kelvin:", kelvin)

    elif choice == 2:
        celsius, kelvin = fahrenheit_to_other(temp_array)
        print("\n✅ Results:")
        print("Input Temperatures (Fahrenheit):", temp_array)
        print("Converted to Celsius:", celsius)
        print("Converted to Kelvin:", kelvin)

    elif choice == 3:
        celsius, fahrenheit = kelvin_to_other(temp_array)
        print("\n✅ Results:")
        print("Input Temperatures (Kelvin):", temp_array)
        print("Converted to Celsius:", celsius)
        print("Converted to Fahrenheit:", fahrenheit)

# Run program
if __name__ == "__main__":
    main()
