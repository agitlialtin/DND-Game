def room_made_in_heaven(player):
    import random
    father_pucci = {"name": "Father Pucci", "item": "Shield Potion", "spoken": False}
    train_component = {"name": "Train Component", "item": "Coin", "searched": False}
    boot = {"name": "Boot", "item": "Health Potion", "searched": False}
    table = {"name": "Table", "item": "Note", "searched": False}
    cd_player = {"name": "CD Player", "item": "Secret Room Key", "searched": False}
    moon_model = {"name": "Moon Model", "item": "Shield Potion", "searched": False}
    room_of_agony = {"name": "Room of Agony"}
    madeinheaven_objects = [train_component, boot, table, cd_player, moon_model, father_pucci, room_of_agony]
    print(f"You are in the 'Made in Heaven' room.")
    number = 1
    for i in madeinheaven_objects:
        print(f"{number}. {i["name"]}")
        number += 1
    while True:
        try:
            n = int(input(f"What do you want to interact with? Write the number here: "))
        except ValueError:
            print(f"Please enter a valid number.")
            continue
        while n < 1 or n > 7:
            try:
                n = int(input(f"Invalid choice, please try again: "))
                if 1 <= n <= 7:
                    break
            except ValueError:
                print(f"Please enter a valid number.")
                continue
        if n == 7:
            print(f"You are about to enter the Room of Agony. But there is a train part in front of the door. You try to lift it...")
            q = random.randint(1, 20)
            if q + player["Strength"] >= 12:
                print(f"You lifted it successfully.")
                return "Room of Agony"
            else:
                print(f"You couldn't lift it. But you are more determined than ever now.(Your strength goes up by 1!)")
                player["Strength"] += 1
        if n == 6:
            if madeinheaven_objects[n - 1]["spoken"] == False:
                madeinheaven_objects[n - 1]["spoken"] = True
                try:
                    a = int(input(f"Father Pucci: Greetings, stranger. What brings you to this place?\n"
                              f"1.I am merely wandering around. Perhaps I will find something interesting here.\n"
                              f"2.Why should I tell you anything?\n"
                              f"3.I seek the truth, and I believe you can guide me.\n"
                              f"Write your response with number here: "))
                    if a == 1:
                        print(
                            f"Father Pucci: I understand my child but keep this in mind: There is a hidden room beyond these walls. But not everyone is worthy of discovering its secrets. I wish you luck.")
                    elif a == 2:
                        print(
                            f"Father Pucci: You misunderstand me, child. I have no need to know your secrets. I merely wish to understand your intentions. Perhaps you are not ready for what lies ahead...")
                    elif a == 3:
                        print(
                            f"Father Pucci: A seeker of truth. Perhaps fate has brought you here for a reason. There is much you have yet to discover, There is a hidden room beyond these walls. I wish you luck...")
                        y = random.randint(1, 20)
                        z = player["Charisma"]
                        if y + z + 5 >= 15:
                            print(f"Father Pucci gives you a shield potion.")
                            player["Shield Potions"] += 1
                    elif a < 1 or a > 3:
                        print(f"Father Pucci: ???")
                except ValueError:
                    print(f"Father Pucci: ???")
            elif madeinheaven_objects[n - 1]["spoken"] == True:
                print(f"Father Pucci does not care about you no more...")
        elif n != 6 and n != 7:
            if madeinheaven_objects[n-1]["searched"] == False:
                madeinheaven_objects[n - 1]["searched"] = True
                print(f"You searched: {(madeinheaven_objects[n - 1])["name"]}")
                x = random.randint(1, 20)
                wit = player["Wit"]
                print(f"Dice: {wit + x}")
                if wit + x >= 12:
                    if (madeinheaven_objects[n - 1]["item"]) == None:
                        print(f"There is no item in this object.")
                    else:
                        print(f"You found {madeinheaven_objects[n - 1]["item"]}!")
                        a = madeinheaven_objects[n - 1]["item"]
                        if (a == "Coin" or a == "Note" or a == "Secret Room Key" or a == "Antique Sword") == True:
                            player["Inventory"].append(madeinheaven_objects[n - 1]["item"])
                        elif a == "Health Potion":
                            player["Health Potions"] += 1
                        elif a == "Shield Potion":
                            player["Shield Potions"] += 1
                        madeinheaven_objects[n - 1]["item"] = None

                else:
                    print(f"You found nothing.")
            else:
                print(f"You have already searched the object!")
def room_of_agony(player):
    import random
    print(f"You have entered the Room of Agony...")
    human_skeleton = {"name": "Human Skeleton", "item": "Coin", "searched": False}
    red_dragon = {"name": "Red Dragon", "item": "Antique Sword", "searched": False}
    fire_place = {"name": "Fire Place", "item": "Health Potion", "searched": False}
    bear_trap = {"name": "Bear Trap", "item": "Coin", "searched": False}
    broken_mirror = {"name": "Broken Mirror", "item": "Note", "searched": False}
    made_in_heaven_room = {"name": "Room Made in Heaven"}
    boss_room = {"name": "Final Room"}
    hall_of_judgement_room = {"name": "Hall of Judgement"}
    room_of_agony_objects = [human_skeleton, red_dragon, fire_place, bear_trap, broken_mirror, boss_room, hall_of_judgement_room, made_in_heaven_room]
    number = 1
    for i in room_of_agony_objects:
        print(f"{number}. {i["name"]}")
        number += 1
        while True:
            try:
                m = int(input(f"What do you want to interact with? Write the number here: "))
            except ValueError:
                print(f"Please enter a valid number.")
                continue
            while m < 1 or m > 8:
                try:
                    m = int(input(f"Invalid choice, please try again: "))
                    if 1 <= m <= 8:
                        break
                except ValueError:
                    print(f"Please enter a valid number.")
                    continue
            if m == 7:
                print(f"You try to enter the Hall of Judgement...\n"
                      f"Suddenly you feel rumbling under your feet.\n"
                      f"Up on the stairs you see a rolling boulder coming towards you, you try to outrun it...")
                z = random.randint(1, 20)
                if z + player["Dexterity"] >= 15:
                    print(f"Nice, you managed to escape the boulder.")
                    return "Hall of Judgement"
                else:
                    if player["Health"] > 7:
                        print(f"You barely managed to escape, but while you were escaping your ankle got hurt.")
                        player["Health"] -= 7
                        return "Hall of Judgement"
                    else:
                        print(f"You got knocked out while escaping with low health.")
                        player["Health"] = 1
                        return "Hall of Judgement"
            if m != 6 and m != 7:
                if room_of_agony_objects[m - 1]["searched"] == False:
                    room_of_agony_objects[m - 1]["searched"] = True
                    print(f"You searched: {(room_of_agony_objects[m - 1])["name"]}")
                    j = random.randint(1, 20)
                    wit = player["Wit"]
                    print(f"Dice: {wit + j}")
                    if wit + j >= 12:
                        if (room_of_agony_objects[m - 1]["item"]) == None:
                            print(f"There is no item in this object.")
                        else:
                            print(f"You found {room_of_agony_objects[m - 1]["item"]}!")
                            room_of_agony_objects[m - 1]["item"] = None
                    else:
                        print(f"You found nothing.")
                else:
                    print(f"You have already searched the object!")