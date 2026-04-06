import random

def get_int(prompt, min_val=1):
    while True:
        try:
            value = int(input(prompt))
            if value >= min_val:
                return value
            else:
                print(f"Please enter a number >= {min_val}.")
        except ValueError:
            print("Invalid input. Please enter a number.")

def get_choice(prompt, options):
    while True:
        choice = input(prompt).strip().lower()
        if choice in options:
            return choice
        print(f"Invalid choice. Please type {', '.join(options)}.")

def monty_hall_round(amount_doors):
    
    # Step 1: Set up doors with range n.
    doors = list(range(1, amount_doors + 1))

    # Step 2: Randomly place the car
    car_door = random.choice(doors)

    # Step 3: Player makes a random choice
    while True:
        try:
            player_choice = int(input("Which door do you want to open?: "))
            if player_choice in doors:
                break
            else:
                print(f"Please choose a door between 1 and {amount_doors}.")
        except ValueError:
            print("Invalid input. Please enter a number.")
    
    print(f"\nYou have chosen door #{player_choice}!")

    # Step 4: Host reveals all goat doors except one.
    if player_choice == car_door:
        # Player picked correctly -> host keeps ONE random goat door closed
        remaining_doors = [door for door in doors if door != player_choice]
        other_door = random.choice(remaining_doors)
    else:
        # Player picked wrong -> host keeps the car door closed
        other_door = car_door
        
    print(f"The host has revealed some doors! All doors except for #{player_choice} "
          f"and #{other_door} have been revealed to be goats! BaaAaah.\n")

    # Step 5: Switch or stay
    print("Would you like to switch doors or stay with the door you chose?\n")
    choice = get_choice("Type 'swap' or 'keep': ", ['swap', 'keep'])
    
    if choice == "swap":
        # Swap to the only remaining unopened door
        final_choice = other_door
    else:
        final_choice = player_choice

    # Step 6: Check if player won
    if final_choice == car_door:
        print(f"\nYou chose door #{final_choice}. You won a car!\n")
    else:
        print(f"\nYou chose door #{final_choice}. Womp womp, you lost but get to pet a lovely goat.\n")

def monty_hall_simulation(amount_doors, switch_choice):
    doors = list(range(1, amount_doors + 1))
    
    car_door = random.choice(doors)
    player_choice = random.choice(doors)
    
    # Host logic
    if player_choice == car_door:
        remaining_doors = [door for door in doors if door != player_choice]
        other_door = random.choice(remaining_doors)
    else:
        other_door = car_door
    
    # Swap or Keep
    if switch_choice:
        final_choice = other_door
    else:
        final_choice = player_choice
        
    return final_choice == car_door

def run_simulation(trials, amount_doors):
    swap_wins = 0
    keep_wins = 0
    
    for _ in range(trials):
        doors = list(range(1, amount_doors + 1))
        car_door = random.choice(doors)
        player_choice = random.choice(doors)
        
        if player_choice == car_door:
            keep_wins += 1
            remaining = [door for door in doors if door != player_choice]
            other_door = random.choice(remaining)
        else:
            other_door = car_door
            swap_wins += 1
    
    print(f"\nAfter {trials} trials with {amount_doors}: ")
    print(f"Swapping won {swap_wins} times ({swap_wins / trials:.2%})")
    print(f"Keeping the door won {keep_wins} times ({keep_wins / trials:.2%})")

# Informs the user of the rules of the game.
print("You are now playing the Monty Hall game. There are many doors, with only 1 door containing your prize."
          "\nIf you choose the correct door, you win a car. Behind every other door is a goat."
          "\nOnly the host knows where the car is. You do not get to keep the goat if picked.\n")
    
# Ask player for amount of doors
amount_doors = get_int("How many doors would you like in your game?: ")

while True:
    monty_hall_round(amount_doors)
    again = input("Play again? (y/n/auto): ").strip().lower()
    
    while again not in ('y', 'n', 'auto'):
        print("This is not a valid input. Please input y, n, or auto.")
        again = input("Play again? (y/n/auto): ").strip().lower()
    
    if again == 'n':
        break
    
    if again == 'auto':
        sim_doors = get_int("How many doors for your simulation?: ")
        run_simulation(1000, amount_doors)
        break
