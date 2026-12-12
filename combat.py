import random


def start_combat(player, enemy):
    input("Press [ENTER] to start the battle...")
    print(f"\nThe {enemy["Name"]} approaches!")
    print()
    
    max_health = 30 if "Copper Armor" in player["Inventory"] else 20    
    player_attack = 3 + player["Strength"] if "Antique Sword" in player["Inventory"] else player["Strength"]
    
    
    while player["Health"] > 0 and enemy["Health"] > 0:
        
        print(f"{player["Name"]} HP: {player["Health"]}")
        print(f"{enemy["Name"]} HP: {enemy["Health"]}")
        option = 1
        potion = None
        spell = None
        
        
        print()
        print(f"[{option}] Attack")
        attack = option
        option += 1

        if "Fireball Spell" in player["Inventory"]:
         
            print(f"[{option}] Use Fireball Spell ({player["Inventory"].count("Fireball Spell")} available)")
            spell = option
            option += 1

        
        if "Health Potion" in player["Inventory"] and player["Health"] < max_health:
        
            print(f"[{option}] Use Health Potion ({player["Inventory"].count("Health Potion")} available)")
            potion = option
            option += 1

             
             
        print(f"[{option}] Run Away")
        leave = option
        print()
        
        choice = input("What do you want to do? (Enter a Number): ")
        print()
        
        
        
        if choice == str(attack):
            dice = random.randint(1, 20)
            print("You've rolled" , dice)
            if dice > 15:
                damage = 5 + player_attack
            elif dice >= 10:
                damage = 3 + player_attack
            else:
                damage = 1 + player_attack 
          
            enemy_old_health = enemy["Health"]
            enemy["Health"] -= damage
            if enemy["Health"] <= 0:
                enemy["Health"] = 0
            print(f"You've dealt {enemy_old_health - enemy["Health"]} damage!") 
        
        
        elif choice == str(spell):
            player["Inventory"].remove("Fireball Spell")
            enemy_old_health = enemy["Health"]
            enemy["Health"] -= 10
            if enemy["Health"] <= 0:
                enemy["Health"] = 0 
            print(f"Your fireball dealt {enemy_old_health - enemy["Health"]} damage!")


        elif choice == str(potion):
            old_health = player["Health"]
            player["Health"] += 5
            player["Inventory"].remove("Health Potion")
    
            if player["Health"] > max_health:
                player["Health"] = max_health
            
            print(f"You've restored {player["Health"] - old_health} HP!")

                    
        elif choice == str(leave):
            print(f"You run away from the {enemy["Name"]}, only to find out that the door you came from is locked. It seems like the {enemy["Name"]} went to sleep again and rehealed, perhaps you will have an even harder time now...")
            
            return "quit"
        
        else:
            print("Invalid choice, try again.")
            print()
            continue
        
        
        
        if enemy["Health"] > 0:
            enemy_damage = random.randint(enemy["Min Damage"], enemy["Max Damage"])
            player_old_health = player["Health"]
            player["Health"] -= enemy_damage
            if player["Health"] <= 0:
                player["Health"] = 0
            print(f"The {enemy["Name"]} dealt {player_old_health - player["Health"]} damage!")
            print()
        
    if player["Health"] <= 0:
        print("You've been defeated!")
        return "defeat"
    if enemy["Health"] <= 0:
        print(f"You've defeated the {enemy["Name"]}!")
        return "victory"


