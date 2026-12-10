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
    print(f"0. Inventory")
    while True:
        player["Inventory"].sort()
        try:
            n = int(input(f"What do you want to interact with? Write the number here: "))
        except ValueError:
            print(f"Please enter a valid number.")
            continue
        while n < 0 or n > 7:
            try:
                n = int(input(f"Invalid choice, please try again: "))
                if 0 <= n <= 7:
                    break
            except ValueError:
                continue
        numara = 1
        if n == 0:
            for j in player["Inventory"]:
                print(f"{numara}.{j}")
                numara += 1
            print(f"0.Exit inventory.")
            while True:
                try:
                    k = int(input(f"What do you want to interact with from your inventory? Write the number here: "))
                except ValueError:
                    print(f"Please enter a valid number: ")
                    continue
                while k < 0 or k > len(player["Inventory"]):
                    try:
                        k = int(input(f"Invalid choice, please try again: "))
                        if 0 <= k <= len(player["Inventory"]):
                            break
                    except ValueError:
                        print(f"Please enter a valid number.")
                        continue
                if  k == 0:
                    print(f"You closed your inventory.")
                    break
                if player["Inventory"][k - 1] == "Coin":
                    print(f"It is a coin made of gold, legends say when there is 3 coins alltogether they make a beverage that heals you...")
                elif player["Inventory"][k - 1] == "Note":
                    print(f"A Forgotten Note\n"
                          f"Among countless books, one holds more than knowledge.\n"
                          f"The answer lies within the very thing you seek.\n"
                          f"Four letters reveal the truth.\n"
                          f"Take the first letter of each word:\n"
                          f"Beneath Old Oak, Knowledge...")
                elif player["Inventory"][k - 1] == "Secret Room Key":
                    print(f"A key.. it might be related to a note?..")
                elif player["Inventory"][k - 1] == "Boss Room Key":
                    print(f"The key that opens the gate of freedom?")
                elif player["Inventory"][k - 1] == "Health Potion":
                    if player["Health"] < 20:
                        print(f"You used a health potion.")
                        player["Health"] += 5
                        if player["Health"] > 20:
                            player["Health"] = 20
                        print(f"You have {player["Health"]} health points now.")
                    elif player["Health"] == 20:
                        print(f"You already have maximum amount of HP")
                elif player["Inventory"][k - 1] == "Shield Potion":
                    print(f"You used one of your shield potions.")
                elif player["Inventory"][k - 1] == "Antique Sword":
                    print(f"An used, old but sharp sword. Might come in handy in fights.(It grants you +3 strength boost!)")
                elif player["Inventory"][k - 1] == "Copper Armor":
                    print(f"A copper armor that is still in good shape.(It grants you +10 HP!)")
        elif n == 7:
            print(f"You are about to enter the Room of Agony. But there is a train part in front of the door. You try to lift it...")
            q = random.randint(1, 20)
            if q + player["Strength"] >= 12:
                print(f"You lifted it successfully.")
                return "Room of Agony"
            else:
                print(f"You couldn't lift it. But you are more determined than ever now.(Your strength goes up by 1!)")
                player["Strength"] += 1
        elif n == 6:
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
                            player["Inventory"].append("Shield Potion")
                    elif a < 1 or a > 3:
                        print(f"Father Pucci: ???")
                except ValueError:
                    print(f"Father Pucci: ???")
            elif madeinheaven_objects[n - 1]["spoken"] == True:
                print(f"Father Pucci does not care about you no more...")
        elif n == 4:
            if madeinheaven_objects[n-1]["searched"] == False:
                madeinheaven_objects[n - 1]["searched"] = True
                print(f"You searched: {(madeinheaven_objects[n - 1])["name"]}")
                x = random.randint(1, 20)
                wit = player["Wit"]
                print(f"Dice: {wit + x}")
                if wit + x >= 1:
                    if (madeinheaven_objects[n - 1]["item"]) == None:
                        print(f"There is no item in this object.")
                    else:
                        print(f"You found {madeinheaven_objects[n - 1]["item"]}!")
                        player["Inventory"].append(madeinheaven_objects[n - 1]["item"])
                else:
                    print(f"You found nothing.")
            else:
                print(f"You have already searched the object!")
        elif n != 6 and n != 7 and n != 0 and n != 4:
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
                        player["Inventory"].append(madeinheaven_objects[n - 1]["item"])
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
    broken_mirror = {"name": "Broken Mirror", "item": "Armor", "searched": False}
    made_in_heaven_room = {"name": "Room Made in Heaven"}
    boss_room = {"name": "Final Room"}
    hall_of_judgement_room = {"name": "Hall of Judgement"}
    room_of_agony_objects = [human_skeleton, red_dragon, fire_place, bear_trap, broken_mirror, boss_room, hall_of_judgement_room, made_in_heaven_room]
    number = 1
    for i in room_of_agony_objects:
        print(f"{number}. {i["name"]}")
        number += 1
    print(f"0. Inventory")
    while True:
            try:
                m = int(input(f"What do you want to interact with? Write the number here: "))
            except ValueError:
                print(f"Please enter a valid number.")
                continue
            while m < 0 or m > 8:
                try:
                    m = int(input(f"Invalid choice, please try again: "))
                    if 0 <= m <= 8:
                        break
                except ValueError:
                    print(f"Please enter a valid number.")
                    continue
            numara = 1
            if m == 0:
                for j in player["Inventory"]:
                    print(f"{numara}.{j}")
                    numara += 1
                print(f"0.Exit inventory.")
                while True:
                    try:
                        k = int(
                            input(f"What do you want to interact with from your inventory? Write the number here: "))
                    except ValueError:
                        print(f"Please enter a valid number: ")
                        continue
                    while k < 0 or k > len(player["Inventory"]):
                        try:
                            k = int(input(f"Invalid choice, please try again: "))
                            if 0 <= k <= len(player["Inventory"]):
                                break
                        except ValueError:
                            print(f"Please enter a valid number.")
                            continue
                    if k == 0:
                        print(f"You closed your inventory.")
                        break
                    if player["Inventory"][k - 1] == "Coin":
                        print(
                            f"It is a coin made of gold, legends say when there is 3 coins alltogether they make a beverage that heals you...")
                    elif player["Inventory"][k - 1] == "Note":
                        print(f"A Forgotten Note\n"
                              f"Among countless books, one holds more than knowledge.\n"
                              f"The answer lies within the very thing you seek.\n"
                              f"Four letters reveal the truth.\n"
                              f"Take the first letter of each word:\n"
                              f"Beneath Old Oak, Knowledge...")
                    elif player["Inventory"][k - 1] == "Secret Room Key":
                        print(f"A key.. it might be related to a note?..")
                    elif player["Inventory"][k - 1] == "Boss Room Key":
                        print(f"The key that opens the gate of freedom?")
                    elif player["Inventory"][k - 1] == "Health Potion":
                        if player["Health"] < 20:
                            print(f"You used a health potion.")
                            player["Health"] += 5
                            if player["Health"] > 20:
                                player["Health"] = 20
                            print(f"You have {player["Health"]} health points now.")
                        elif player["Health"] == 20:
                            print(f"You already have maximum amount of HP")
                    elif player["Inventory"][k - 1] == "Shield Potion":
                        print(f"You used one of your shield potions.")
                    elif player["Inventory"][k - 1] == "Antique Sword":
                        print(
                            f"An used, old but sharp sword. Might come in handy in fights.(It grants you +3 strength boost!)")
                    elif player["Inventory"][k - 1] == "Copper Armor":
                        print(f"A copper armor that is still in good shape.(It grants you +10 HP!)")
            elif m == 5:
                if room_of_agony_objects[m - 1]["searched"] == False:
                    room_of_agony_objects[m - 1]["searched"] = True
                    print(f"You approach a broken mirror, catching your own reflection.\n"
                          f"You notice something strange: in the reflection, you are wearing an armor.\n"
                          f"After a while you have decided to take the armor from your reflection.")
                    o = random.randint(1, 20)
                    if o + player["Wit"] >= 15:
                        print(f"You took the armor from your reflection without a scratch. Now your reflection does not have an armor.")
                        player["Inventory"].append("Copper Armor")
                    elif o + player["Wit"] < 15:
                        print(f"As you try to take the armor, your reflection resists. In the struggle, you cut your hand. You leave with an armor and an injury.")
                        player["Inventory"].append("Copper Armor")
                        if player["Health"] > 5:
                            player["Health"] -= 5
                        elif player["Health"] <= 5:
                            player["Health"] = 1
                elif room_of_agony_objects[m - 1]["searched"] == True:
                    print(f"You have already searched the object!")
            elif m == 2:
                if room_of_agony_objects[m - 1]["searched"] == False:
                    room_of_agony_objects[m - 1]["searched"] = True
                    print(f"You choose to approach the Red Dragon while he is sleeping.\n"
                          f"You notice that under Red Dragon's tail there is an old sword-like object, after a while you decided to have a look.")
                    p = random.randint(1, 20)
                    if p + player["Wit"] < 12:
                        print(f"You woke the Red Dragon and he is not very comfortable about that.\n"
                              f"The Red Dragon slams you with his tail to the other side of the room... That must have really hurt.\n"
                              f"You lost 10 HP!")
                        if player["Health"] > 10:
                            player["Health"] -= 10
                        elif player["Health"] <= 10:
                            player["Health"] = 1
                    elif p + player["Wit"] >= 12:
                        print(f"You lift his tail very carefully and take the sword with you.")
                        player["Inventory"].append("Antique Sword")
                elif room_of_agony_objects[m - 1]["searched"] == True:
                    print(f"You have already investigated the Red Dragon.")
            elif m == 7:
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
            elif m != 6 and m != 7 and m != 0:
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