def create_player():
    a = input(f"Give your hero a name: ")
    inventory = []
    player_info = {"Name": a, "Health": 20, "Potions": 1, "Strength": 1, "Dexterity": 1, "Intelligence": 1, "Charisma": 1, "Wit": 1, "Inventory": inventory}
    b = input(f"You can make one of your attribute stronger (Strength, Dexterity, Intelligence, Charisma and Wit), which one do you want it to be? Write your answer here: ")
    b = b.lower()
    if b == "strength":
         player_info["Strength"] = 3
    elif b == "dexterity":
        player_info["Dexterity"] = 3
    elif b == "intelligence":
        player_info["Intelligence"] = 3
    elif b == "charisma":
        player_info["Charisma"] = 3
    elif b == "wit":
        player_info["Wit"] == 3
    return player_info
#player = create_player()
def show_player(player):
    print(f"Your hero's name: {player["Name"]}\n"
          f"Health: {player["Health"]} | Potions: {player["Potions"]}\n"
          f"Attributes\n"
          f"Strength: {player["Strength"]}\n"
          f"Dexterity: {player["Dexterity"]}\n"
          f"Intelligence: {player["Intelligence"]}\n"
          f"Charisma: {player["Charisma"]}\n"
          f"Wit: {player["Wit"]}\n"
          f"Potions: {player["Potions"]}")
    if player["Inventory"] == []:
        print(f"Your inventory is empty.")
    else:
        print(f"Inventory: {player["Inventory"]}")
#show_player(player)