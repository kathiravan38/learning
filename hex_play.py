
class HexPlay:
    def hex_to_int(self, hex):
        return int(hex, 16)

    def int_to_hex(self, int):
        return hex(int)

def main():
    play = HexPlay()
    print("***HEX PLAY***")
    print("\n1. hexadecimal to integer\n2. integer to hexadecimal")
    choice=0
    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("value error")

    match choice:
        case 1:
            hex_string = input("Enter hexadecimal string: ").upper()
            result = play.hex_to_int(hex_string)
            print(f"Converted Integer: {result}")
        case 2:
            integer = int(input("Enter integer: "))
            result = play.int_to_hex(integer)
            print(f"Converted hexadecimal: {result[2:]}")
        case _:
            print("Invalid choice")

main()