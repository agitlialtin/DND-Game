import random


def start_combat(player, enemy):
    input("Press [ENTER] to start the battle...")
    print(f"\nThe {enemy["Name"]} approaches!")
    print()
    
    max_health = 30 if "Copper Armor" in player["Inventory"] else 20    
    player_attack = player["Strength"]
    
    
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
            dice = random.randint(1, 20) + player_attack
            print("You've rolled" , dice - player_attack)
            if dice > 15:
                damage = 5
            elif dice >= 10:
                damage = 3
            else:
                damage = 1
          
            enemy_old_health = enemy["Health"]
            enemy["Health"] -= damage
            if enemy["Health"] <= 0:
                enemy["Health"] = 0
            print(f"You've dealt {enemy_old_health - enemy["Health"]} damage!") 
        
        
        elif spell is not None and choice == str(spell):
            player["Inventory"].remove("Fireball Spell")
            enemy_old_health = enemy["Health"]
            enemy["Health"] -= 10
            if enemy["Health"] <= 0:
                enemy["Health"] = 0 
            print(f"Your fireball dealt {enemy_old_health - enemy["Health"]} damage!")


        elif potion is not None and choice == str(potion):
            old_health = player["Health"]
            player["Health"] += 5
            player["Inventory"].remove("Health Potion")
    
            if player["Health"] > max_health:
                player["Health"] = max_health
            
            print(f"You've restored {player["Health"] - old_health} HP!")

                    
        elif choice == str(leave):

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


