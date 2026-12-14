# Starting file for YOUR FINAL PROJECT
# Name: Philip R.
# Date: 12/10/2026
# Multiverse Mayhem - Battle Tournament
# Course: CS 31

import csv
import os
import random
import time


FILE_NAME = os.path.join(os.path.dirname(__file__), "fighters.csv")

# List of starting fighters
fighters = [
    "Zoro", "Franky", "Chopper", "Nico Robin", "Incineroar", "Baki",
    "Ippo", "Megaman", "Spiderman", "Venom", "Wolerine", "Hulk",
    "Deadpool", "Naruto", "Tanjirou", "Aang"
]

# Character information 
FIELDS = [
    "name", "type", "strength", "agility", "intelligence", "endurance",
    "speed", "hp", "win", "losses"
]

# Randomly choose a fighter type
def get_fighter_type():
    number = random.randint(1, 3)
    if number == 1:
        return "Swordman"
    if number == 2:
        return "Brawler"
    return "Special Ability User"

# Generate random character stats
def generate_character(name):
    return {
        "name": name,
        "type": get_fighter_type(),
        "strength": random.randint(5, 20),
        "agility": random.randint(5, 20),
        "intelligence": random.randint(5, 20),
        "endurance": random.randint(5, 20),
        "speed": random.randint(5, 20),
        "hp": 100,
        "win": 0,
        "losses": 0
    }

# Save characters to CSV file
def save_characters(characters):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(characters)


# Load characters from CSV file
def load_characters_from_csv():
    characters = []
    try:
        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.DictReader(file)
            for character in reader:
                for stat in FIELDS[2:]:
                    character[stat] = int(character[stat])
                characters.append(character)
    except FileNotFoundError:
        characters = [generate_character(name) for name in fighters]
        save_characters(characters)

    return characters

# Display character stats
def show_character_stats(character):
    print()
    print("=" * 40)
    for stat, value in character.items():
        print(f"{stat.capitalize():15} {value}")
    print("=" * 40)

# Create a new character
def create_character(characters):
    name = input("Enter the name of the character: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    for character in characters:
        if character["name"].lower() == name.lower():
            print("Character with this name already exists.")
            return

    character = generate_character(name)
    characters.append(character)
    save_characters(characters)
    print("Character created successfully.")
    show_character_stats(character)

# List all characters
def list_characters(characters):
    print()
    print("=" * 95)
    print("MULTIVERSE FIGHTER ROSTER")
    print("=" * 95)
    print(f"{'Name':18} {'Type':23} {'Strength':10} {'Agility':10} {'Intelligence':12} "
          f"{'Endurance':10} {'Speed':10} {'HP':5} {'Win':5} {'Losses':7}")

    for character in characters:
        print(f"{character['name']:18} {character['type']:23} {character['strength']:<10} "
              f"{character['agility']:<10} {character['intelligence']:<12} "
              f"{character['endurance']:<10} {character['speed']:<10} {character['hp']:<5} "
              f"{character['win']:<5} {character['losses']:<7}")
    print("=" * 95)


# Search for a character by name
def search_character(characters):
    name = input("Enter character name: ").strip()
    for character in characters:
        if character["name"].lower() == name.lower():
            show_character_stats(character)
            return
    print("Character not found.")


# Delete a character by name
def delete_character(characters):
    name = input("Enter character to delete: ").strip()

    for character in characters:
        if character["name"].lower() == name.lower():
            confirm = input("Are you sure? (Y/N): ").strip().lower()
            if confirm == "y":
                characters.remove(character)
                save_characters(characters)
                print("Character deleted successfully.")
            else:
                print("Deletion canceled.")
            return

    print("Character not found.")

# Choose a fighter
def choose_fighter(characters):
    if not characters:
        print("There are no fighters available.")
        return None

    while True:
        print()
        for i, character in enumerate(characters, start=1):
            print(f"{i}. {character['name']}")

        try:
            choice = int(input("Choose your fighter: "))
            if 1 <= choice <= len(characters):
                return characters[choice - 1]
            print("Invalid fighter number.")
        except ValueError:
            print("Please enter a number.")

# Display health bar
def show_health_bar(name, health, max_health):
    health = max(0, health)
    bars = int(health / max_health * 20)
    print(f"{name}:")
    print("[" + "#" * bars + "-" * (20 - bars) + "]")
    print(f"HP: {health}/{max_health}")

# Show who won the battle
def show_winner(name):
    print()
    print("=" * 40)
    print("Battle Result")
    print("Winner:", name)
    print("=" * 40)


# Turn-based battle system
def fight(player, enemy, manual, characters):
    player_health = player["hp"]
    enemy_health = enemy["hp"]

    print()
    print("Battle Start")
    print(f"{player['name']} vs {enemy['name']}")

    while player_health > 0 and enemy_health > 0:
        print()
        show_health_bar(player["name"], player_health, player["hp"])
        show_health_bar(enemy["name"], enemy_health, enemy["hp"])

        defending = False

        if manual == "1":
            print()
            print("1. Normal Attack")
            print("2. Special Attack")
            print("3. Defend")
            print("4. Heal")
            print("5. Run")
            action = input("Choose your action: ").strip()
        else:
            action = random.choice(["1", "2", "4"])

# Normal attack 
        if action == "1":
            damage = random.randint(5, player["strength"])
            enemy_health -= damage
            print(f"{player['name']} attacks for {damage} damage!")
    
        # Special attack
        elif action == "2":
            damage = random.randint(5, player["strength"]) + 5
            enemy_health -= damage
            print(f"{player['name']} uses a special attack!")
            print(f"Damage: {damage}")
        
        # Defend
        elif action == "3":
            defending = True
            print(f"{player['name']} is defending!")
        # Heal
        elif action == "4":
            old_health = player_health
            player_health = min(player["hp"], player_health + random.randint(5, 15))
            print(f"{player['name']} healed for {player_health - old_health} HP!")
        # Run away 
        elif action == "5":
            print(f"{player['name']} ran away!")
            player["losses"] += 1
            enemy["win"] += 1
            save_characters(characters)
            return
        else:
            print("Invalid action.")
            continue

        time.sleep(0.5)

        # Enemy attack or heals
        if enemy_health <= 0:
            break

        enemy_action = random.choice(["1", "4"])
        if enemy_action == "4" and enemy_health < enemy["hp"]:
            old_health = enemy_health
            enemy_health = min(enemy["hp"], enemy_health + random.randint(5, 15))
            print(f"{enemy['name']} healed for {enemy_health - old_health} HP!")
        else:
            damage = random.randint(5, enemy["strength"])
            if defending:
                damage = max(0, damage - 5)
            player_health -= damage
            print(f"{enemy['name']} attacks for {damage} damage!")

    
    # Record wins and losses
    if player_health <= 0:
        winner = enemy
        loser = player
    else:
        winner = player
        loser = enemy

    winner["win"] += 1
    loser["losses"] += 1

    # Upgrade the winner's stats
    winner["strength"] += 1
    winner["endurance"] += 1

    show_winner(winner["name"])

    print("Winner gained 1 strength and 1 endurance!")

    save_characters(characters)
    return winner

# Battle function
def battle(characters):
    if len(characters) < 2:
        print("You need at least two fighters to battle.")
        return

    print()
    print("1. Choose both fighters")
    print("2. Random battle")
    choice = input("Choose battle type: ").strip()

    if choice == "1":
        print("Choose player fighter:")
        player = choose_fighter(characters)
        if player is None:
            return

        opponents = [character for character in characters if character is not player]
        print("Choose the opponent fighter:")
        enemy = choose_fighter(opponents)
        if enemy is None:
            return
    elif choice == "2":
        player, enemy = random.sample(characters, 2)
    else:
        print("Invalid choice.")
        return

    print()
    print("1. Manual Battle")
    print("2. Automatic Battle")
    manual = input("Enter 1 or 2: ").strip()

    if manual in ("1", "2"):
        fight(player, enemy, manual, characters)
    else:
        print("Invalid choice.")


# Tournament function
def tournament(characters):
    if len(characters) < 8:
        print("You need at least 8 fighters to start a tournament.")
        return

    contestants = random.sample(characters, 8)

    print()
    print("=" * 40)
    print("MULTIVERSE MAYHEM BATTLE TOURNAMENT")
    print("=" * 40)

    for character in contestants:
        print(character["name"])

    round_number = 1
    while len(contestants) > 1:
        print()
        print(f"Tournament Round {round_number}")

        winners = []
        for i in range(0, len(contestants), 2):
            player = contestants[i]
            enemy = contestants[i + 1]
            winners.append(fight(player, enemy, "2", characters))

        contestants = winners
        round_number += 1

    print()
    show_winner(contestants[0]["name"])

# Main function
def main():
    characters = load_characters_from_csv()

    while True:
        print()
        print("=" * 40)
        print("MULTIVERSE MAYHEM")
        print("=" * 40)
        print("1. List fighters")
        print("2. Search fighter")
        print("3. Create fighter")
        print("4. Delete fighter")
        print("5. Battle")
        print("6. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            list_characters(characters)
        elif choice == "2":
            search_character(characters)
        elif choice == "3":
            create_character(characters)
        elif choice == "4":
            delete_character(characters)
        elif choice == "5":
            if len(characters) < 2:
                print("You need at least two fighters to battle.")
                continue

            print("\nChoose player fighter:")
            player = choose_fighter(characters)
            if player is None:
                continue

            print("\nChoose enemy fighter:")
            enemy = choose_fighter(characters)
            if enemy is None:
                continue
            if enemy is player:
                print("Choose a different enemy fighter.")
                continue

            manual = input("Manual battle? (1 for yes, 2 for no): ").strip()
            fight(player, enemy, manual, characters)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
