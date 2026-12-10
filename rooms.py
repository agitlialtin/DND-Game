father_pucci = {"name": "Father Pucci", "item": "Fireball Spell", "spoken": False}
train_component = {"name": "Train Component", "item": "Coin", "searched": False}
boot = {"name": "Boot", "item": "Health Potion", "searched": False}
table = {"name": "Table", "item": "Note", "searched": False}
cd_player = {"name": "CD Player", "item": "Secret Room Key", "searched": False}
moon_model = {"name": "Moon Model", "item": "Health Potion", "searched": False}
room_of_agony = {"name": "Room of Agony"}
madeinheaven_objects = [train_component, boot, table, cd_player, moon_model, father_pucci, room_of_agony]
def room_made_in_heaven(player):
    import random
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
                elif player["Inventory"][k - 1] == "Ring of Wisdom":
                    print(f"A ring that makes you more clever? Sounds interesting...(Your intelligence goes up by 3!)")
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
                    if ("Copper Armor" in player["Inventory"]) == False:
                        if player["Health"] < 20:
                            print(f"You used a health potion.")
                            player["Health"] += 5
                            player["Inventory"].remove("Health Potion")
                            numara = 1
                            for j in player["Inventory"]:
                                print(f"{numara}.{j}")
                                numara += 1
                            if player["Health"] > 20:
                                player["Health"] = 20
                            print(f"You have {player["Health"]} health points now.")
                        elif player["Health"] == 20:
                            print(f"You already have maximum amount of HP")
                    elif ("Copper Armor" in player["Inventory"]) == True:
                        if player["Health"] < 30:
                            print(f"You used a health potion.")
                            player["Health"] += 5
                            player["Inventory"].remove("Health Potion")
                            numara = 1
                            for j in player["Inventory"]:
                                print(f"{numara}.{j}")
                                numara += 1
                            if player["Health"] > 30:
                                player["Health"] = 30
                            print(f"You have {player["Health"]} health points now.")
                        elif player["Health"] == 30:
                            print(f"You already have maximum amount of HP")
                elif player["Inventory"][k - 1] == "Fireball Spell":
                    print(f"A fireball spell, might come in handy in fights.")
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
                        print(f"Father Pucci: I understand my child but keep this in mind: There is a hidden room beyond these walls. But not everyone is worthy of discovering its secrets. I wish you luck.")
                    elif a == 2:
                        print(f"Father Pucci: You misunderstand me, child. I have no need to know your secrets. I merely wish to understand your intentions. Perhaps you are not ready for what lies ahead...")
                    elif a == 3:
                        print(f"Father Pucci: A seeker of truth. Perhaps fate has brought you here for a reason. There is much you have yet to discover, There is a hidden room beyond these walls. I wish you luck...")
                        y = random.randint(1, 20)
                        z = player["Charisma"]
                        if y + z + 5 >= 15:
                            print(f"Father Pucci gives you a Fireball Spell.")
                            player["Inventory"].append("Fireball Spell")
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
human_skeleton = {"name": "Human Skeleton", "item": "Coin", "searched": False}
red_dragon = {"name": "Red Dragon", "item": "Antique Sword", "searched": False}
fire_place = {"name": "Fire Place", "item": "Health Potion", "searched": False}
bear_trap = {"name": "Bear Trap", "item": "Coin", "searched": False}
broken_mirror = {"name": "Broken Mirror", "item": "Copper Armor", "searched": False}
made_in_heaven_room = {"name": "Room Made in Heaven"}
boss_room = {"name": "Final Room"}
hall_of_judgement_room = {"name": "Hall of Judgement"}
room_of_agony_objects = [human_skeleton, red_dragon, fire_place, bear_trap, broken_mirror, boss_room, hall_of_judgement_room, made_in_heaven_room]
def room_of_agony(player):
    import random
    print(f"You have entered the Room of Agony...")
    number = 1
    for i in room_of_agony_objects:
        print(f"{number}. {i["name"]}")
        number += 1
    print(f"0. Inventory")
    while True:
            player["Inventory"].sort()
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
                    elif player["Inventory"][k - 1] == "Ring of Wisdom":
                        print(f"A ring that makes you more clever? Sounds interesting...(Your intelligence goes up by 3!)")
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
                        if ("Copper Armor" in player["Inventory"]) == False:
                            if player["Health"] < 20:
                                print(f"You used a health potion.")
                                player["Health"] += 5
                                player["Inventory"].remove("Health Potion")
                                numara = 1
                                for j in player["Inventory"]:
                                    print(f"{numara}.{j}")
                                    numara += 1
                                if player["Health"] > 20:
                                    player["Health"] = 20
                                print(f"You have {player["Health"]} health points now.")
                            elif player["Health"] == 20:
                                print(f"You already have maximum amount of HP")
                        elif ("Copper Armor" in player["Inventory"]) == True:
                            if player["Health"] < 30:
                                print(f"You used a health potion.")
                                player["Health"] += 5
                                player["Inventory"].remove("Health Potion")
                                numara = 1
                                for j in player["Inventory"]:
                                    print(f"{numara}.{j}")
                                    numara += 1
                                if player["Health"] > 30:
                                    player["Health"] = 30
                                print(f"You have {player["Health"]} health points now.")
                            elif player["Health"] == 30:
                                print(f"You already have maximum amount of HP")
                    elif player["Inventory"][k - 1] == "Fireball Spell":
                        print(f"A fireball spell, might come in handy in fights.")
                    elif player["Inventory"][k - 1] == "Antique Sword":
                        print(f"An used, old but sharp sword. Might come in handy in fights.(It grants you +3 strength boost!)")
                    elif player["Inventory"][k - 1] == "Copper Armor":
                        print(f"A copper armor that is still in good shape.(It grants you +10 HP!)")
            elif m == 8:
                print(f"You head back to the Room Made in Heaven")
                return "Made in Heaven"
            elif m == 5:
                if room_of_agony_objects[m - 1]["searched"] == False:
                    room_of_agony_objects[m - 1]["searched"] = True
                    print(f"You approach a broken mirror, catching your own reflection.\n"
                          f"You notice something strange: in the reflection, you are wearing an armor.\n"
                          f"After a while you have decided to take the armor from your reflection.")
                    o = random.randint(1, 20)
                    if o + player["Wit"] >= 15:
                        print(f"You took the armor from your reflection without a scratch. Now your reflection does not have an armor.")
                        player["Health"] = 30
                        player["Inventory"].append("Copper Armor")
                    elif o + player["Wit"] < 15:
                        print(f"As you try to take the armor, your reflection resists. In the struggle, you cut your hand. You leave with an armor and an injury.")
                        player["Health"] = 30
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
                        player["Strength"] += 3
                        player["Inventory"].append("Antique Sword")
                elif room_of_agony_objects[m - 1]["searched"] == True:
                    print(f"You have already investigated the Red Dragon.")
            elif m == 6:
                if ("Boss Room Key" in player["Inventory"]) == True:
                    print(f"You used the Boss Room Key you have found earlier to open the door.")
                    return "Boss Room"
                elif ("Boss Room Key" in player["Inventory"]) == False:
                    print(f"You do not have the key to unlock the lock on the door.")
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
            elif m != 6 and m != 7 and m != 0 and m!= 2 and m != 8:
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
                            player["Inventory"].append(room_of_agony_objects[m - 1]["item"])
                            room_of_agony_objects[m - 1]["item"] = None
                    else:
                        print(f"You found nothing.")
                else:
                    print(f"You have already searched the object!")
judgement_statue = {"name": "Judgement Statue", "item": "Coin", "searched": False}
ancient_book = {"name": "Ancient Book", "item": "Ring of Wisdom", "searched": False}
broken_altar = {"name": "Broken Altar", "item": "Health Potion", "searched": False}
scales_of_justice = {"name": "Scales of Justice", "item": "Boss Room Key", "searched": False}
sealed_chest = {"name": "Sealed Chest", "item": "Coin", "searched": False}
room_of_agony_door = {"name": "Room of Agony"}
secret_room = {"name": "Secret Room"}
hall_of_judgement_objects = [judgement_statue, ancient_book, broken_altar, scales_of_justice, sealed_chest, room_of_agony_door, secret_room]
def hall_of_judgement(player):
    import random
    print(f"You have entered the room 'Hall of Judgement'.")
    number = 1
    for i in hall_of_judgement_objects:
        print(f"{number}. {i["name"]}")
        number += 1
    print(f"0. Inventory")
    while True:
            player["Inventory"].sort()
            try:
                m = int(input(f"What do you want to interact with? Write the number here: "))
            except ValueError:
                print(f"Please enter a valid number.")
                continue
            while m < 0 or m > 7:
                try:
                    m = int(input(f"Invalid choice, please try again: "))
                    if 0 <= m <= 7:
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
                    elif player["Inventory"][k - 1] == "Ring of Wisdom":
                        print(f"A ring that makes you more clever? Sounds interesting...(Your intelligence goes up by 3!)")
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
                        if ("Copper Armor" in player["Inventory"]) == False:
                            if player["Health"] < 20:
                                print(f"You used a health potion.")
                                player["Health"] += 5
                                player["Inventory"].remove("Health Potion")
                                numara = 1
                                for j in player["Inventory"]:
                                    print(f"{numara}.{j}")
                                    numara += 1
                                if player["Health"] > 20:
                                    player["Health"] = 20
                                print(f"You have {player["Health"]} health points now.")
                            elif player["Health"] == 20:
                                print(f"You already have maximum amount of HP")
                        elif ("Copper Armor" in player["Inventory"]) == True:
                            if player["Health"] < 30:
                                print(f"You used a health potion.")
                                player["Health"] += 5
                                player["Inventory"].remove("Health Potion")
                                numara = 1
                                for j in player["Inventory"]:
                                    print(f"{numara}.{j}")
                                    numara += 1
                                if player["Health"] > 30:
                                    player["Health"] = 30
                                print(f"You have {player["Health"]} health points now.")
                            elif player["Health"] == 30:
                                print(f"You already have maximum amount of HP")
                    elif player["Inventory"][k - 1] == "Fireball Spell":
                        print(f"A fireball spell, might come in handy in fights.")
                    elif player["Inventory"][k - 1] == "Antique Sword":
                        print(
                            f"An used, old but sharp sword. Might come in handy in fights.(It grants you +3 strength boost!)")
                    elif player["Inventory"][k - 1] == "Copper Armor":
                        print(f"A copper armor that is still in good shape.(It grants you +10 HP!)")
            elif m == 4:
                if scales_of_justice["searched"] == False:
                    scales_of_justice["searched"] = True
                    print(f"You saw an angel statue, she is holding a scale. It looks like it represents JUSTICE.\n"
                          f"You examine the scales and find a key bearing the same symbol as the lock in the Room of Agony.")
                    player["Inventory"].append("Boss Room Key")
                elif scales_of_justice["searched"] == True:
                    print(f"There is nothing to check...")
            elif m == 2:
                if ancient_book["searched"] == False:
                    ancient_book["searched"] = True
                    print(f"While you were wandering you saw a ancient book. After a while you decided to check whats it about.")
                    u = random.randint(1, 20)
                    if u + player["Intelligence"] >= 12:
                        print(f"Upon searching the book, you find a glowing ring, you wear it.")
                        player["Intelligence"] += 3
                        player["Inventory"].append("Ring of Wisdom")
                    else:
                        print(f"The book looks so complex, so you just let go of it.")
                elif ancient_book["searched"] == True:
                    print(f"You have already searched the object!")
            elif m == 6:
                print(f"You are headed to The Room of Agony.")
                return "Room of Agony"
            elif m == 7:
                if ("Secret Room Key" in player["Inventory"]) == False:
                    print(f"You do not have the required key to open this door.")
                elif ("Secret Room Key" in player["Inventory"]) == True:
                    if ("Note" in player["Inventory"]) == True:
                        a = ""
                        while a != "BOOK":
                            a = input(f"Please enter the password: ")
                            if a == "Exit":
                                return "Hall of Judgement"
                            if a != "BOOK":
                                print(f"Invalid password, please try again.")
                                print(f"If you want to exit, type 'Exit'. You can always come back.")
                        if a == "BOOK":
                            print(f"You have entered the secret room...")
                            return "Secret Room"
                    elif ("Note" in player["Inventory"]) == False:
                        print(f"You do not have the password.")
            elif m != 7 and m != 6 and m != 0:
                if hall_of_judgement_objects[m - 1]["searched"] == False:
                    hall_of_judgement_objects[m - 1]["searched"] = True
                    print(f"You searched: {(hall_of_judgement_objects[m - 1])["name"]}")
                    j = random.randint(1, 20)
                    wit = player["Wit"]
                    print(f"Dice: {wit + j}")
                    if wit + j >= 12:
                        if (hall_of_judgement_objects[m - 1]["item"]) == None:
                            print(f"There is no item in this object.")
                        else:
                            print(f"You found {hall_of_judgement_objects[m - 1]["item"]}!")
                            player["Inventory"].append(hall_of_judgement_objects[m - 1]["item"])
                            hall_of_judgement_objects[m - 1]["item"] = None
                    else:
                        print(f"You found nothing.")
                else:
                    print(f"You have already searched the object!")