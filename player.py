def create_player():
    a = input(f"Give your hero a name: ")
    inventory = ["Health Potion"]
    player_info = {"Name": a, "Health": 20, "Health Potions": 1, "Shield Potions": 0, "Strength": 1, "Dexterity": 1, "Intelligence": 1, "Charisma": 1, "Wit": 1, "Inventory": inventory}
    b = input(f"You can choose one role, this role will determine your attributes. Those are your choices:\n"
              f"Attributes/Roles    | Brute | Scout | Scholar | Charmer | Investigator |\n"
              f"Strength:           |   3   |   1   |    1    |    1    |       1      |\n"
              f"Dexterity:          |   1   |   3   |    1    |    1    |       1      |\n"
              f"Intelligence:       |   1   |   1   |    3    |    1    |       1      |\n"
              f"Charisma:           |   1   |   1   |    1    |    3    |       1      |\n"
              f"Wit:                |   1   |   1   |    1    |    1    |       3      |\n"
              f"Please choose your role: ")
    b = b.lower()
    while True:
        if (b == "brute" or b == "scout" or b == "scholar" or b == "charmer" or b == "investigator") == False:
            b = input(f"Please enter a valid role!: ")
            b = b.lower()
        else:
            break
    print(b)
    if b == "brute":
         player_info["Strength"] = 3
    elif b == "scout":
        player_info["Dexterity"] = 3
    elif b == "scholar":
        player_info["Intelligence"] = 3
    elif b == "charmer":
        player_info["Charisma"] = 3
    elif b == "investigator":
        player_info["Wit"] = 3
    return player_info
def show_player(player):
    print(f"Your hero's name: {player["Name"]}\n"
          f"Health: {player["Health"]} | Potions: {player["Health Potions"]}\n"
          f"Attributes\n"
          f"Strength:       {player["Strength"]}\n"
          f"Dexterity:      {player["Dexterity"]}\n"
          f"Intelligence:   {player["Intelligence"]}\n"
          f"Charisma:       {player["Charisma"]}\n"
          f"Wit:            {player["Wit"]}\n"
          f"Health Potions: {player["Health Potions"]}\n"
          f"Shield Potions: {player["Shield Potions"]}")
    if player["Inventory"] == []:
        print(f"Your inventory is empty.")
    else:
        print(f"Inventory: {player["Inventory"]}")