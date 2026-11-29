class TempConvertor:

    def celsius_to_fahrenheit(self):
        celsius = float(input("Enter the celsius: "))
        fahrenheit = (celsius * 9/5) +32
        return fahrenheit


    def celsius_to_kelvin(self):
        celsius = float(input("Enter the celsius: "))
        kelvin = celsius+273.15
        return kelvin


    def fahrenheit_to_celsius(self):
        fahren = float(input("Enter the fahrenheit: "))
        celsius = (fahren - 32) * 5/9
        return celsius


    def fahrenheit_to_kelvin(self):
        fahren = float(input("Enter the fahrenheit: "))
        kelvin = (fahren - 32) * 5/9 + 273.15
        return kelvin

    def kelvin_to_celsius(self):
        kelvin = float(input("Enter the kelvin: "))
        celsius = kelvin - 273.15
        return celsius

    def kelvin_to_fahrenheit(self):
        kelvin = float(input("Enter the kelvin: "))
        fahren = (kelvin - 273.15) * 9/5 + 32
        return fahren


print("***TEMPERATURE CONVERTOR***")
temp_convertor = TempConvertor()
while True:
    print("\n***HERE CHOICES(1 TO 7)***")
    print("1. celsius_to_fahrenheit\n2. celsius_to_kelvin\n3. fahrenheit_to_celsius\n4. fahrenheit_to_kelvin\n5. kelvin_to_celsius\n6. kelvin_to_fahrenheit\n7. exit")
    choice = int(input("Enter the choice: "))

    match choice:
        case 1:
            fahren = temp_convertor.celsius_to_fahrenheit()
            print(f"Fahrenheit: {round(fahren,2)}")

        case 2:
            kelvin = temp_convertor.celsius_to_kelvin()
            print(f"Kelvin: {round(kelvin,2)}")

        case 3:
            celsius = temp_convertor.fahrenheit_to_celsius()
            print(f"Celsius: {round(celsius,2)}")

        case 4:
            kelvin = temp_convertor.fahrenheit_to_kelvin()
            print(f"Kelvin: {round(kelvin,2)}")

        case 5:
            celsius = temp_convertor.kelvin_to_celsius()
            print(f"Celsius: {round(celsius,2)}")

        case 6:
            fahren = temp_convertor.kelvin_to_fahrenheit()
            print(f"Fahrenheit: {round(fahren,2)}")

        case 7:
            print("EXITING.....")
            break
        case _:
            print("Invalid Choice")

