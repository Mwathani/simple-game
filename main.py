# Get user input
passenger_name = input("Enter you name: ")
should_we_play = input("Should we play? Yes/No: ").lower()

if should_we_play == "yes":
    choice = input("Do you want to cross the highway? Yes/No: ").lower()
    if choice == "yes":
        check_left_right = input("After checking right and left do you see any vehicle near you?: Yes/No ").lower()
        if check_left_right == "yes":
            print(f"Don't cross,wait first to make sure no vehicle near")
        elif check_left_right == "no":
            passengers_vehicle = input("Have you seen a passengers vehicle? Yes/No: ").lower()
            if passengers_vehicle == "yes":
                print(f"Get inside that have to your destination stage")
            else:
                print(f"It's a walking distance I don't need to be carried by a vehicle")
    else:
        print(f"No,I'm not going anywhere")
else:
    print(f"Game is over")