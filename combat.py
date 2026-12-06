import random


def start_combat(player, enemy):
    print(f"\nA {enemy["Name"]} approaches!")
    print()
    
    while player["Health"] > 0 and enemy["Health"] > 0:
        
        print(f"{player["Name"]} HP: {player["Health"]}")
        print(f"{enemy["Name"]} HP: {enemy["Health"]}")
        option = 1
        use_potion = None
       
        print()
        print(f"[{option}] Attack")
        attack = option
        option += 1
        
        if player["Potions"] > 0 and player["Health"] < 20:
            print(f"[{option}] Use Potion ({player["Potions"]} available)")
            use_potion = option
            option += 1
        
        print(f"[{option}] Quit")
        leave = option
        print()
        
        choice = input("What do you want to do? (Enter a Number): ")
        print()
        
        
        
        if choice == str(attack):
            damage = random.randint(1, 6) + player["Strength"]
            enemy["Health"] -= damage
            print(f"You've dealt {damage} damage!")
            
        elif player["Potions"] > 0 and player["Health"] < 20 and choice == str(use_potion):
            old_health = player["Health"]
            player["Health"] += 5
            player["Potions"] -= 1
            if player["Health"] > 20:
                player["Health"] = 20
            print(f"You've restored {player["Health"] - old_health} HP!")
                    
        elif choice == str(leave):
            print("You've ran away...")
            break
        
        else:
            print("Invalid choice, try again.")
            print()
            continue
        
        
        
        if enemy["Health"] > 0:
            enemy_damage = random.randint(enemy["Min Damage"], enemy["Max Damage"])
            player["Health"] -= enemy_damage
            print(f"The {enemy["Name"]} dealt {enemy_damage} damage!")
            print()
        
    if player["Health"] <= 0:
        print("You've been defeated!")
        
    if enemy["Health"] <= 0:
        print(f"You've defeated the {enemy["Name"]}!")



