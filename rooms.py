from player import show_player

father_pucci = {"name": "Father Pucci", "item": "Fireball Spell", "spoken": False}
train_component = {"name": "Train Component", "item": "Coin", "searched": False}
boot = {"name": "Boot", "item": "Health Potion", "searched": False}
table = {"name": "Table", "item": "Note", "searched": False}
cd_player = {"name": "CD Player", "item": "Secret Room Key", "searched": False}
moon_model = {"name": "Moon Model", "item": "Coin", "searched": False}
room_of_agony = {"name": "Room of Agony"}
madeinheaven_objects = [train_component, boot, table, cd_player, moon_model, father_pucci, room_of_agony]

from combat import start_combat
from enemies import guard
from sprites import heavenmap, agonymap, judgementmap, secretmap, finalmap, mastersprite, puccisprite, guardsprite, \
    gameover, secretend, goodend, badend, thanks
from title import slowtext
import time

def room_made_in_heaven(player):
    import random
    heavenmap()
    print(f"You are in Made in Heaven.")
    print()
    while True:
        print()
        number = 1
        for i in madeinheaven_objects:
            print(f"[{number}] {i["name"]}")
            number += 1
        print(f"[0] Inventory")
        print(f"[-1] Player Stats")
        player["Inventory"].sort()
        while player["Inventory"].count("Coin") >= 3:
            print(f"Your 3 coins got turned into a health potion.")
            player["Inventory"].append("Health Potion")
            player["Inventory"].remove("Coin")
            player["Inventory"].remove("Coin")
            player["Inventory"].remove("Coin")
        try:
            n = int(input(f"What do you want to interact with? Write the number here: "))
            print()
        except ValueError:
            print(f"Please enter a valid number.")
            print()
            continue
        while n < -1 or n > 7:
            try:
                n = int(input(f"Invalid choice, please try again: "))
                print()
                if -1 <= n <= 7:
                    break
            except ValueError:
                continue
        numara = 1
        if n == -1:
            show_player(player)
        elif n == 0:
            for j in player["Inventory"]:
                print(f"[{numara}] {j}")
                numara += 1
            print(f"[0] Exit inventory.")
            while True:
                try:
                    k = int(input(f"What do you want to interact with from your inventory? Write the number here: "))
                    print()
                except ValueError:
                    print(f"Please enter a valid number: ")
                    print()
                    continue
                while k < 0 or k > len(player["Inventory"]):
                    try:
                        k = int(input(f"Invalid choice, please try again: "))
                        print()
                        if 0 <= k <= len(player["Inventory"]):
                            break
                    except ValueError:
                        print(f"Please enter a valid number.")
                        print()
                        continue
                if k == 0:
                    print(f"You closed your inventory.")
                    print()
                    break
                if player["Inventory"][k - 1] == "Coin":
                    print(f"It is a coin made of gold, legends say when there is 3 coins alltogether they make a beverage that heals you...")
                elif player["Inventory"][k - 1] == "Fate Changer":
                    print(f"An ancient artifact said to hold the power to defy destiny itself. It is said that those who possess it can change an outcome that was once thought inevitable. But be warned... fate always demands a price.")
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
                                print(f"[{numara}] {j}")
                                numara += 1
                            print(f"[0] Exit inventory.")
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
                                print(f"[{numara}] {j}")
                                numara += 1
                            print(f"[0] Exit inventory.")
                            if player["Health"] > 30:
                                player["Health"] = 30
                            print(f"You have {player["Health"]} health points now.")
                        elif player["Health"] == 30:
                            print(f"You already have maximum amount of HP")
                elif player["Inventory"][k - 1] == "Fireball Spell":
                    print(f"A fireball spell, might come in handy in fights.")
                elif player["Inventory"][k - 1] == "Antique Sword":
                    print(f"A used, old but sharp sword. Might come in handy in fights.(It grants you +3 strength boost!)")
                elif player["Inventory"][k - 1] == "Copper Armor":
                    print(f"A copper armor that is still in good shape.(It grants you +10 HP!)")
        elif n == 7:
            print(f"You are about to enter the Room of Agony. But there is a train component in front of the door. You try to lift it...")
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
                    puccisprite()
                    a = int(input(f"Father Pucci: Greetings, stranger. What brings you to this place?\n"
                              f"[1] I am merely wandering around. Perhaps I will find something interesting here.\n"
                              f"[2] Why should I tell you anything?\n"
                              f"[3] I seek the truth, and I believe you can guide me.\n"
                              f"Write your response with number here: "))
                    print()
                    if a == 1:
                        print(f"Father Pucci: I understand my child, but keep this in mind: There is a hidden room beyond these walls. But not everyone is worthy of discovering its secrets. I wish you luck.")
                    elif a == 2:
                        print(f"Father Pucci: You've misunderstood me, child. I have no need to know your secrets. I merely wish to understand your intentions. Perhaps you are not ready for what lies ahead...")
                    elif a == 3:
                        print(f"Father Pucci: A seeker of truth. Perhaps fate has brought you here for a reason. There is much you have yet to discover, there is a hidden room beyond these walls. I wish you luck...")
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
                print(f"Father Pucci does not care about you anymore...")
        elif n == 4 or n == 3:
            if madeinheaven_objects[n - 1]["searched"] == False:
                madeinheaven_objects[n - 1]["searched"] = True
                print(f"You searched: {(madeinheaven_objects[n - 1])["name"]}")
                x = random.randint(1, 20)
                wit = player["Wit"]
                print(f"Dice: {x}")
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
        elif n != 6 and n != 7 and n != 0 and n != 4 and n != 3:
            if madeinheaven_objects[n-1]["searched"] == False:
                madeinheaven_objects[n - 1]["searched"] = True
                print(f"You searched: {(madeinheaven_objects[n - 1])["name"]}")
                x = random.randint(1, 20)
                wit = player["Wit"]
                print(f"Dice: {x}")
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
made_in_heaven_room = {"name": "Made in Heaven"}
boss_room = {"name": "Final Room"}
hall_of_judgement_room = {"name": "Hall of Judgement"}
room_of_agony_objects = [human_skeleton, red_dragon, fire_place, bear_trap, broken_mirror, boss_room, hall_of_judgement_room, made_in_heaven_room]
def room_of_agony(player):
    import random
    agonymap()
    print(f"You have entered the Room of Agony...")
    while True:
        print()
        number = 1
        for i in room_of_agony_objects:
            print(f"[{number}] {i["name"]}")
            number += 1
        print(f"[0] Inventory")
        print(f"[-1] Player Stats")
        player["Inventory"].sort()
        while player["Inventory"].count("Coin") >= 3:
            print(f"Your 3 coins got turned into a health potion.")
            player["Inventory"].append("Health Potion")
            player["Inventory"].remove("Coin")
            player["Inventory"].remove("Coin")
            player["Inventory"].remove("Coin")
        try:
            m = int(input(f"What do you want to interact with? Write the number here: "))
            print()
        except ValueError:
            print(f"Please enter a valid number.")
            continue
        while m < -1 or m > 8:
            try:
                m = int(input(f"Invalid choice, please try again: "))
                print()
                if -1 <= m <= 8:
                    break
            except ValueError:
                print(f"Please enter a valid number.")
                continue
        numara = 1
        if m == -1:
            show_player(player)
        elif m == 0:
            for j in player["Inventory"]:
                print(f"[{numara}] {j}")
                numara += 1
            print(f"[0] Exit inventory.")
            while True:
                    try:
                        k = int(input(f"What do you want to interact with from your inventory? Write the number here: "))
                        print()
                    except ValueError:
                        print(f"Please enter a valid number: ")
                        continue
                    while k < 0 or k > len(player["Inventory"]):
                        try:
                            k = int(input(f"Invalid choice, please try again: "))
                            print()
                            if 0 <= k <= len(player["Inventory"]):
                                break
                        except ValueError:
                            print(f"Please enter a valid number.")
                            continue
                    if k == 0:
                        print(f"You closed your inventory.")
                        break
                    if player["Inventory"][k - 1] == "Coin":
                        print(f"It is a coin made of gold, legends say when there is 3 coins alltogether they make a beverage that heals you...")
                    elif player["Inventory"][k - 1] == "Fate Changer":
                        print(f"An ancient artifact said to hold the power to defy destiny itself. It is said that those who possess it can change an outcome that was once thought inevitable. But be warned... fate always demands a price.")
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
                                    print(f"[{numara}] {j}")
                                    numara += 1
                                print(f"[0] Exit inventory.")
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
                                    print(f"[{numara}] {j}")
                                    numara += 1
                                print(f"[0] Exit inventory.")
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
                print(f"You head back to Made in Heaven")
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
                    print(f"Dice: {j}")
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
    judgementmap()
    print(f"You have entered the room 'Hall of Judgement'.")
    while True:
        print()
        number = 1
        for i in hall_of_judgement_objects:
            print(f"[{number}] {i["name"]}")
            number += 1
        print(f"[0] Inventory")
        print(f"[-1] Player Stats")
        player["Inventory"].sort()
        while player["Inventory"].count("Coin") >= 3:
                print(f"Your 3 coins got turned into a health potion.")
                player["Inventory"].append("Health Potion")
                player["Inventory"].remove("Coin")
                player["Inventory"].remove("Coin")
                player["Inventory"].remove("Coin")
        try:
                m = int(input(f"What do you want to interact with? Write the number here: "))
                print()
        except ValueError:
                print(f"Please enter a valid number.")
                continue
        while m < -1 or m > 7:
                try:
                    m = int(input(f"Invalid choice, please try again: "))
                    print()
                    if -1 <= m <= 7:
                        break
                except ValueError:
                    print(f"Please enter a valid number.")
                    continue
        numara = 1
        if m == -1:
            show_player(player)
        elif m == 0:
                for j in player["Inventory"]:
                    print(f"[{numara}] {j}")
                    numara += 1
                print(f"[0] Exit inventory.")
                while True:
                    try:
                        k = int(input(f"What do you want to interact with from your inventory? Write the number here: "))
                    except ValueError:
                        print(f"Please enter a valid number: ")
                        continue
                    while k < 0 or k > len(player["Inventory"]):
                        try:
                            k = int(input(f"Invalid choice, please try again: "))
                            print()
                            if 0 <= k <= len(player["Inventory"]):
                                break
                        except ValueError:
                            print(f"Please enter a valid number.")
                            continue
                    if k == 0:
                        print(f"You closed your inventory.")
                        break
                    if player["Inventory"][k - 1] == "Coin":
                        print(f"It is a coin made of gold, legends say when there is 3 coins alltogether they make a beverage that heals you...")
                    elif player["Inventory"][k - 1] == "Fate Changer":
                        print(f"An ancient artifact said to hold the power to defy destiny itself. It is said that those who possess it can change an outcome that was once thought inevitable. But be warned... fate always demands a price.")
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
                                    print(f"[{numara}] {j}")
                                    numara += 1
                                print(f"[0] Exit inventory.")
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
                                    print(f"[{numara}] {j}")
                                    numara += 1
                                print(f"[0] Exit inventory.")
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
                            print()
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
                    print(f"Dice: {j}")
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
debate_stand = {"name": "Master Debater's Stand", "item": "Fate Changer", "searched": False}
ancient_scroll = {"name": "Ancient Scroll", "item": "Fireball Spell", "searched": False}
hall_of_judgement_room = {"name": "Hall of Judgement"}
secret_room_objects = [debate_stand, hall_of_judgement_room, ancient_scroll]
def secret_room(player):
    secretmap()
    print(f"After all your effort you have finally entered the secret room.")
    while True:
        print()
        number = 1
        for i in secret_room_objects:
            print(f"[{number}] {i["name"]}")
            number += 1
        print(f"[0] Inventory")
        print(f"[-1] Player Stats")
        player["Inventory"].sort()
        while player["Inventory"].count("Coin") >= 3:
                print(f"Your 3 coins got turned into a health potion.")
                player["Inventory"].append("Health Potion")
                player["Inventory"].remove("Coin")
                player["Inventory"].remove("Coin")
                player["Inventory"].remove("Coin")
        try:
                m = int(input(f"What do you want to interact with? Write the number here: "))
                print()
        except ValueError:
                print(f"Please enter a valid number.")
                continue
        while m < -1 or m > 3:
                try:
                    m = int(input(f"Invalid choice, please try again: "))
                    print()
                    if -1 <= m <= 3:
                        break
                except ValueError:
                    print(f"Please enter a valid number.")
                    continue
        numara = 1
        if m == -1:
            show_player(player)
        elif m == 3:
                if ancient_scroll["searched"] == False:
                    ancient_scroll["searched"] = True
                    print(f"As you explore the room, something catches your eye: an ancient scroll lying nearby.\n"
                          f"Unable to resist your curiosity, you carefully unroll it.\n"
                          f"Suddenly, the scroll begins to glow, releasing a shower of shimmering sparks.\n"
                          f"As the light fades, you find yourself holding a Fireball Spell.")
                    player["Inventory"].append("Fireball Spell")
                elif ancient_scroll["searched"] == True:
                    print(f"You have already searched the object.")
        elif m == 2:
                print(f"You head back to the room 'Hall of Judgement'.")
                return "Hall of Judgement"
        elif m == 0:
                for j in player["Inventory"]:
                    print(f"[{numara}] {j}")
                    numara += 1
                print(f"[0] Exit inventory.")
                while True:
                    try:
                        k = int(input(f"What do you want to interact with from your inventory? Write the number here: "))
                        print()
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
                        print(f"It is a coin made of gold, legends say when there is 3 coins alltogether they make a beverage that heals you...")
                    elif player["Inventory"][k - 1] == "Fate Changer":
                        print(f"An ancient artifact said to hold the power to defy destiny itself.\n"
                              f"It is said that those who possess it can change an outcome that was once thought inevitable.\n"
                              f"But be warned... fate always demands a price.")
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
                                    print(f"[{numara}] {j}")
                                    numara += 1
                                print(f"[0] Exit inventory.")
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
                                    print(f"[{numara}] {j}")
                                    numara += 1
                                print(f"[0] Exit inventory.")
                                if player["Health"] > 30:
                                    player["Health"] = 30
                                print(f"You have {player["Health"]} health points now.")
                            elif player["Health"] == 30:
                                print(f"You already have maximum amount of HP")
                    elif player["Inventory"][k - 1] == "Fireball Spell":
                        print(f"A fireball spell, might come in handy in fights.")
                    elif player["Inventory"][k - 1] == "Antique Sword":
                        print(
                            f"A used, old but sharp sword. Might come in handy in fights.(It grants you +3 strength boost!)")
                    elif player["Inventory"][k - 1] == "Copper Armor":
                        print(f"A copper armor that is still in good shape.(It grants you +10 HP!)")
        if m == 1:
                if debate_stand["searched"] == False:
                    debate_stand["searched"] = True
                    points = 0
                    print(f"You saw the Master Debater's(C.K.'s) Stand... He invites you to have a conversation")
                    while True:
                        try:
                            mastersprite()
                            t = int(input(f"All of a sudden he starts to debate with you...\n"
                                          f"C.K.: Do you believe that people control their own destiny, or is everything already written?\n"
                                          f"[1] Everything is predetermined. No one can escape their fate.\n"
                                          f"[2] Our choices shape our destiny. We are responsible for our future.\n"
                                          f"[3] Destiny exists, but only the strongest can change it.\n"
                                          f"Please write you answer here as a number: "))
                            print()
                            break
                        except ValueError:
                            print(f"Please enter a valid number.")
                            continue
                    while t < 1 or t > 3:
                        try:
                            t = int(input(f"Invalid choice, please try again: "))
                            print()
                            if 1 <= t <= 3:
                                break
                        except ValueError:
                            print(f"Please enter a valid number.")
                            continue
                    if t == 2:
                        print(f"C.K. seems to approve of your answer.")
                        print()
                        points += 1
                    else:
                        print(f"C.K.'s expression darkens. He expected a different answer from you.")
                        print()
                    while True:
                        try:
                            t = int(input(f"C.K.: If you had to sacrifice someone you love to save 1,000 people, would you do it?\n"
                                          f"[1] Yes. Saving 1,000 lives is worth the sacrifice.\n"
                                          f"[2] No. I could never sacrifice someone I love.\n"
                                          f"[3] It depends on who that person is and the circumstances.\n"
                                          f"Please write you answer here as a number: "))
                            print()
                            break
                        except ValueError:
                            print(f"Please enter a valid number.")
                            continue
                    while t < 1 or t > 3:
                        try:
                            t = int(input(f"Invalid choice, please try again: "))
                            print()
                            if 1 <= t <= 3:
                                break
                        except ValueError:
                            print(f"Please enter a valid number.")
                            continue
                    if t == 2:
                        print(f"C.K. nods...")
                        print()
                        points += 1
                    else:
                        print(f"C.K. lets out a quiet sigh. It seems you failed to understand his point.")
                        print()
                    while True:
                        try:
                            t = int(input(f"C.K.: Those who sacrificed their lives for a cause... Those who never got to see the future they fought for... Were their lives meaningless?\n"
                                          f"[1] Yes. If they never witnessed the result of their sacrifice, their lives were meaningless.\n"
                                          f"[2] Their sacrifice matters only if it leads to victory. Otherwise, it was all in vain.\n"
                                          f"[3] No. Their lives were not meaningless. Their sacrifices become part of the future they helped others reach.\n"
                                          f"Please write you answer here as a number: "))
                            print()
                            break
                        except ValueError:
                            print(f"Please enter a valid number.")
                            continue
                    while t < 1 or t > 3:
                        try:
                            t = int(input(f"Invalid choice, please try again: "))
                            print()
                            if 1 <= t <= 3:
                                break
                        except ValueError:
                            print(f"Please enter a valid number.")
                            continue
                    if t == 3:
                        print(f"For the first time, C.K. seems genuinely relieved.")
                        print()
                        points += 1
                    else:
                        print(f"C.K. slowly shakes his head, seemingly unconvinced.")
                        print()
                    if points >= 2:
                        print(f"C.K.:Interesting... You do not simply accept the world as it is. You question it, challenge it, and perhaps... you are worthy of changing it.")
                        print(f"C.K. gives you an item that even fate itself couldn't bear...")
                        print()
                        player["Inventory"].append("Fate Changer")
                    elif points < 2:
                        print(f"C.K. seems deeply disappointed... It appears you couldn't live up to his standards.")
                        print()
                elif debate_stand["searched"] == True:
                    print(f"You have already debated with The Master Debater....")
shining_armor = {"name": "Shining Armor", "item": "True Key", "searched": False}
locked_door = {"name": "A Locked Door", "item": None, "searched": False}
boss_room_objects = [shining_armor, locked_door]
def boss_room(player):
    import random
    finalmap()
    print(f"You step into the final chamber.\n"
        "The air is heavy. Every step echoes through the vast hall.\n"
        "At the far end of the room, a figure stands motionless, covered in shining armor.\n"
        "There is no turning back now.\n"
        "You have fought, suffered, and made your choices. Every action has led you here.\n"
        "But what is justice, really?\n"
        "Is it punishing those who have done wrong?\n"
        "Or accepting the consequences of your own actions?\n"
        "The time for judgment has come.\n"
        "\n"
        "Let justice be served...")
    while True:
        print()
        number = 1
        for i in boss_room_objects:
            print(f"[{number}] {i["name"]}")
            number += 1
        print(f"[0] Inventory")
        print(f"[-1] Player Stats")
        player["Inventory"].sort()
        while player["Inventory"].count("Coin") >= 3:
                print(f"Your 3 coins got turned into a health potion.")
                player["Inventory"].append("Health Potion")
                player["Inventory"].remove("Coin")
                player["Inventory"].remove("Coin")
                player["Inventory"].remove("Coin")
        try:
                m = int(input(f"What do you want to interact with? Write the number here: "))
                print()
        except ValueError:
                print(f"Please enter a valid number.")
                continue
        while m < -1 or m > 2:
                try:
                    m = int(input(f"Invalid choice, please try again: "))
                    print()
                    if -1 <= m <= 2:
                        break
                except ValueError:
                    print(f"Please enter a valid number.")
                    continue
        numara = 1
        if m == -1:
            show_player(player)
        elif m == 1:
                if shining_armor["searched"] == False:

                    print(f"You approach the shining armor, its surface reflecting the faint light of the chamber.\n"
                            "At first, it appears to be nothing more than an abandoned suit of armor.\n"
                            "But as you move closer, you hear a faint metallic sound coming from within...\n"
                            "Suddenly, the armor begins to move.\n"
                            "Two glowing eyes emerge from beneath the helmet.\n"
                            "A deep voice echoes through the chamber:\n"
                            '"You have come far, stranger. But your journey ends here."\n'
                            "The armor raises its weapon and steps forward.\n"
                            "THE GUARD HAS AWAKENED!")
                    guardsprite()
                    result = start_combat(player, guard.copy())
                    if ("Fate Changer" in player["Inventory"]) == False:
                        if result == "victory":
                            shining_armor["searched"] = True
                            player["Inventory"].append("True Key")
                            print("You found the True Key among the Guard's remains!")
                        elif result == "defeat":
                            time.sleep(1)
                            badend()
                            time.sleep(1)
                            gameover()
                            time.sleep(1)

                            return ""
                        elif result == "quit":
                            print(f"You run away from the Guard, only to find out that the door you came from is locked.\n"
                                  f"It seems like the Guard went to sleep again and rehealed, perhaps you will have an even harder time now...")
                    elif ("Fate Changer" in player["Inventory"]) == True:
                        t = random.randint(1, 2)
                        if t == 1:
                            real_guard = "Mentor Beratus"
                        elif t == 2:
                            real_guard = "Mentor Joseph"
                        if result == "victory":
                            shining_armor["searched"] = True
                            print()
                            slowtext("The Guard falls to his knees, his armor shaking under the weight of his defeat.\n"
                                  "You raise your weapon, ready to deliver the final blow.\n"
                                  "But just before you strike, a familiar voice echoes from beneath the helmet:\n"
                                  "\"Wait... You don't recognize me, do you?\"\n"
                                  "You hesitate and slowly remove his helmet.\n"
                                  "Your eyes widen in disbelief.\n"
                                  f"It is {real_guard}.\n"
                                  "The two of you stare at each other in silence. The enemy you had fought so desperately to defeat was never truly a stranger.\n"
                                  f"{real_guard} slowly stands up and lowers his weapon.\n"
                                  "\"Perhaps fate brought us here for a reason... Perhaps we were never meant to be enemies.\"\n"
                                  "You lower your weapon as well.\n"
                                  "For the first time, there is no battle left to fight.\n"
                                  "The two of you exchange a quiet smile and walk out of the chamber together, leaving the past behind.\n"
                                  "\n"
                                  "FATE HAS BEEN CHANGED." , 0.07)
                            time.sleep(1)
                            secretend()
                            time.sleep(1)
                            thanks()
                            time.sleep(1)
                            return ""
                        elif result == "defeat":
                            print()
                            slowtext("Your strength finally gives out, and you fall to your knees.\n"
                                  "The Guard approaches slowly, raising his weapon for the final blow.\n"
                                  "But just before he strikes, he suddenly stops.\n"
                                  "\"Wait... Don't you recognize me?\"\n"
                                  "He slowly removes his helmet.\n"
                                  "Your eyes widen in disbelief.\n"
                                  f"It is {real_guard}.\n"
                                  "You stare at each other in silence. The enemy you had fought so desperately was never truly a stranger.\n"
                                  f"{real_guard} lowers his weapon and offers you his hand.\n"
                                  "\"Perhaps fate brought us here for a reason... Perhaps we were never meant to be enemies.\"\n"
                                  "You accept his hand and slowly get back on your feet.\n"
                                  "For the first time, there is no battle left to fight.\n"
                                  "The two of you exchange a quiet smile and walk out of the chamber together, leaving the past behind.\n"
                                  "\n"
                                  "FATE HAS BEEN CHANGED." , 0.07)
                            time.sleep(1)
                            secretend()
                            time.sleep(1)
                            thanks()
                            time.sleep(1)
                            return ""
                        elif result == "quit":
                            print(f"You run away from the Guard, only to find out that the door you came from is locked.\n"
                                  f"It seems like the Guard went to sleep again and rehealed, perhaps you will have an even harder time now...")
                else:
                    print(f"The armor lies scattered across the cold stone floor, its once-imposing form reduced to nothing more than broken pieces of metal.\n"
                            "The glowing eyes have faded, and the deep voice that once echoed through the chamber is now silent.\n"
                            "Among the scattered remains, you notice a strange object that seems to have fallen from the armor.\n"
                            "The Guard is defeated. Your path forward is finally clear.")
        elif m == 2:
                if ("True Key" in player["Inventory"]) == False:
                    print(f"This door is locked.")
                else:
                    print()
                    slowtext(f"You insert the True Key into the ancient lock.\n"
                            "For a moment, nothing happens...\n"
                            "Then, a deep rumble echoes throughout the chamber.\n"
                            "The enormous doors begin to open, revealing a path bathed in a faint golden light.\n"
                            "A strange feeling washes over you. Is it fear? Relief? Or perhaps the weight of justice yet to come?\n"
                            "You take a deep breath and step forward.\n"
                            "There is no turning back now.\n"
                            "\n"
                            "Your final judgment awaits." , 0.07)
                    time.sleep(1)
                    goodend()
                    time.sleep(1)
                    thanks()
                    time.sleep(1)
                    return ""
        elif m == 0:
                for j in player["Inventory"]:
                    print(f"[{numara}] {j}")
                    numara += 1
                print(f"[0] Exit inventory.")
                while True:
                    try:
                        k = int(input(f"What do you want to interact with from your inventory? Write the number here: "))
                    except ValueError:
                        print(f"Please enter a valid number: ")
                        continue
                    while k < 0 or k > len(player["Inventory"]):
                        try:
                            k = int(input(f"Invalid choice, please try again: "))
                            print()
                            print()
                            if 0 <= k <= len(player["Inventory"]):
                                break
                        except ValueError:
                            print(f"Please enter a valid number.")
                            continue
                    if k == 0:
                        print(f"You closed your inventory.")
                        print()
                        break
                    if player["Inventory"][k - 1] == "Coin":
                        print(f"It is a coin made of gold, legends say when there is 3 coins alltogether they make a beverage that heals you...")
                    elif player["Inventory"][k - 1] == "Fate Changer":
                        print(f"An ancient artifact said to hold the power to defy destiny itself. It is said that those who possess it can change an outcome that was once thought inevitable. But be warned... fate always demands a price.")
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
                                    print(f"[{numara}] {j}")
                                    numara += 1
                                print(f"[0] Exit inventory.")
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
                                    print(f"[{numara}] {j}")
                                    numara += 1
                                print(f"[0] Exit inventory.")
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