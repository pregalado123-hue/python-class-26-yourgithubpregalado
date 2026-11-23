# Starting file for PROJECT 3
# Name: Philip R.
# Date: 11/22/2026
# CS 31
# Project 3: Multiverse Mayhem 

import random

# Randomly choose a fighter type
def get_fighter_type():
    number = random.randint(1, 3)
    if number == 1:
        return "Swordman"
    elif number == 2:
        return "Brawler"
    else:
        return "Special Ability User"

# Show who won the battle
def show_winner(name):
    print()
    print("Battle Result:")
    print("Winner:", name)

# List of fighters
fighters = [
    "Zoro",
    "Franky",
    "Chopper",
    "Nico Robin",
    "Incineroar",
    "Baki",
    "Ippo",
    "Megaman",
    "Spiderman",
    "Venom",
    "Wolerine",
    "Hulk",
]

print("Multiverse Mayhem")
print("Welcome to the Ultimate Multiverse Arena!")
print("Choose your fighter wisely!")

 # Choose your fighter
print()
print("1. Choose your fighter")
print("2. Randomize your fighter")
choice = input("Enter 1 or 2: ")

if choice == "1":
    print("Please choose your fighter from the list:")
    for i, fighter in enumerate(fighters, 1):
        print(f"{i}. {fighter}")
    fighter_choice = int(input("Enter the number of your choice: "))
    selected_fighter = fighters[fighter_choice - 1]
elif choice == "2":
    selected_fighter = random.choice(fighters)
else:
    print("Invalid choice.")
    selected_fighter = None

if selected_fighter:
    print(f"You have chosen {selected_fighter}!")
    fighter_type = get_fighter_type()
    print("Fighter Type:", fighter_type)

    # Generate random fighter stats
    fighter_stats = {
        "strength": random.randint(5, 20),
        "agility": random.randint(5, 20),
        "intelligence": random.randint(5, 20),
        "endurance": random.randint(5, 20),
        "speed": random.randint(5, 20),
        "hp": random.randint(80, 120)
    }
    print(f"{selected_fighter}'s stats:")
    for stat, value in fighter_stats.items():
        print(f"{stat.capitalize()}: {value}")

# Generate a random opponent
enemy = random.choice(fighters)

# Make the enemy different from the selected fighter
while enemy == selected_fighter:
    enemy = random.choice(fighters)

# Give the enemy random health and strength
enemy_health = random.randint(80, 120)
enemy_strength = random.randint(5, 20)

print()
print("Your opponent")
print(f"Name: {enemy}")
print(f"Health: {enemy_health}")
print(f"Strength: {enemy_strength}")

# Get the player's health
player_health = fighter_stats["hp"]

# Start the battle
print()
print("Battle Start!")
print(f"{selected_fighter} vs {enemy}")

while player_health > 0 and enemy_health > 0:
    damage = random.randint(5, 20)
    enemy_health = enemy_health - damage

    print(f"{selected_fighter} attacks for {damage} damage!")
    print(f"{enemy}'s health: {enemy_health}")

    # Show who won the battle
    if enemy_health > 0:
        enemy_damage = random.randint(5, 20)
        player_health -= enemy_damage
        print(f"{enemy} attacks for {enemy_damage} damage!")
        print(f"{selected_fighter}'s health: {player_health}")
print()

if player_health <= 0: 

    print(f"{selected_fighter} has been defeated!") 
    show_winner(enemy)
elif enemy_health <= 0:
    print(f"{enemy} has been defeated!")
    show_winner(selected_fighter)

    