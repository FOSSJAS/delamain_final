#CONSTANT
_BASE_COST = 10000

#IMPORTS
# Import to display the logo in ASCII art
from PIL import Image

#FUNCTIONS
# Function to display the logo in ASCII art. This function is ChatGPT generated.
def logo():
    # Load the logo
    img = Image.open("delamain.webp").convert("L")

    # Resize for terminal display
    width = 70
    height = int(img.height / img.width * width * 0.5)
    img = img.resize((width, height))

    # Convert pixels into ASCII characters
    ascii_art = ""

    for y in range(img.height):
        for x in range(img.width):
            pixel = img.getpixel((x, y))

            if pixel < 55:
                ascii_art += "#"
            elif pixel < 120:
                ascii_art += "+"
            else:
                ascii_art += " "

        ascii_art += "\n"

    print(ascii_art)


def menu():
    print("Choose one of the following:")
    print("1    Private Transport")
    print("2    Multi-Personnel Transport")
    print("3    Quit")


def vehicles_menu():
    print("Standard:    Archer Hella (No additional cost)(Max: 4 passengers)")
    print("Armored:    Chevillon Emperor (+ €$15,000)(Max: 6 passengers)")
    print("Luxury:    Villefort Alvarado (+ €$20,000)(Max: 4 passengers)")
    print("Speed:    Rayfield Caliburn (+ €$15,000)(Max: 2 passengers)")
    print("Premium:    Aerial Vehicle (+ €$30,000)(Max: 4 passengers)")
    selection = input("Select your vehicle: ")
    print("You have selected the " + selection + " option.")
    print("=====================================================")
    return selection


def travel(selected_vehicle):
    efficiency = [10, 25, 20, 15, 30]
    distance = float(input("Enter the distance to your destination in miles: "))
    if selected_vehicle == "Standard":
        cost = efficiency[0] * distance
        print("=====================================================")
        return cost
    elif selected_vehicle == "Armored":
        cost = efficiency[1] * distance + 15000
        print("=====================================================")
        return cost
    elif selected_vehicle == "Luxury":
        cost = efficiency[2] * distance + 20000
        print("=====================================================")
        return cost
    elif selected_vehicle == "Speed":
        cost = efficiency[3] * distance + 15000
        print("=====================================================")
        return cost
    elif selected_vehicle == "Premium":
        cost = efficiency[4] * distance + 30000
        print("=====================================================")
        return cost
    


def combat():
    print("Would you like to add a combat package to your trip?")
    print("This will include a firearm and knife for yourself and any other passengers.") 
    print("1    Yes")
    print("2    No")
    combat_option = input("Enter your option: ")
    if combat_option == "1":
        print("You have chosen to add a combat package.")
        print("=====================================================")
        return True
    elif combat_option == "2":
        print("You have chosen not to add a combat package.")
        print("=====================================================")
        return False
    else:
        print("Invalid option. Please try again.")
        return combat()


def private_receipt(selected_vehicle, travel_cost, combat_package):
    print("Your receipt:")
    print(f"Base Cost: €${_BASE_COST:.2f}")
    print(f"Vehicle: {selected_vehicle}")
    print(f"Travel Cost: €${travel_cost:.2f}")
    if combat_package:
        print("Combat Package: Yes (+€$1000)")
    else:
        print("Combat Package: No")
    Total = travel_cost + (1000 if combat_package else 0) + _BASE_COST
    print(f"Total Cost: €${Total:.2f}")


def multi_personnel_receipt(selected_vehicle, travel_cost, combat_package, personnel):
    print("Your receipt:")
    print(f"Base Cost: €${_BASE_COST:.2f}")
    print(f"Vehicle: {selected_vehicle}")
    print(f"Travel Cost: €${travel_cost:.2f}")
    if combat_package:
        print("Combat Package: Yes (+€$1000)")
    else:
        print("Combat Package: No")
    Total = travel_cost + (1000 if combat_package else 0) + _BASE_COST
    print(f"Total Cost for {personnel} personnel: €${Total * personnel:.2f}")


def main():
    print("Thank you for choosing Delamain, Night City's most trusted automated transportaion service.")
    logo()
    menu()
    option = input("Enter your option: ")
    if option == "1":
        print("You have chosen Private Transport.")
        print("=====================================================")
        selected_vehicle = vehicles_menu()
        travel_cost = travel(selected_vehicle)
        combat_package = combat()
        private_receipt(selected_vehicle, travel_cost, combat_package)
        print("Have a safe trip!")
    elif option == "2":
        print("You have chosen Multi-Personnel Transport.")
        print("=====================================================")
        personnel = int(input("Enter the number of personnel: "))
        selected_vehicle = vehicles_menu()
        travel_cost = travel(selected_vehicle)
        combat_package = combat()
        multi_personnel_receipt(selected_vehicle, travel_cost, combat_package, personnel)
        print("Have a safe trip!")
    else:
        print("Have a great day!")
    

if __name__ == "__main__":
    main() 