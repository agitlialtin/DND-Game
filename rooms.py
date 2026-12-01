import random
train_component = {"name": "Train Component", "item": "Coin", "searched": False}
boot = {"name": "Boot", "item": "Health Potion", "searched": False}
table = {"name": "Table", "item": "Note", "searched": False}
cd_player = {"name": "CD Player", "item": "Secret Room Key", "searched": False}
moon_model = {"name": "Moon Model", "item": "Shield Potion", "searched": False}
madeinheaven_objects = [train_component, boot, table, cd_player, moon_model]
number = 1
for i in madeinheaven_objects:
    print(f"{number}. {i["name"]}")
    number += 1
while True:
    n = int(input(f"Which object would you like to inspect? Write the number here: "))
    while n < 1 or n > 5:
        n = int(input(f"Invalid choice, please try again: "))
        if 1 <= n <= 5:
            break
    print((madeinheaven_objects[n - 1])["name"])
    if madeinheaven_objects[n-1]["searched"] == False:
        print(f"You search the object.")
        madeinheaven_objects[n - 1]["searched"] = True
    else:
        print(f"You have already searched the object!")
    x = random.randint(1, 20)
    wit = 1
    print(wit + x)
    if wit + x  >= 12:
        print(f"You found something!")
        if (madeinheaven_objects[n - 1]["item"]) == None:
            print(f"There is no item in this object.")
        else:
            print(f"You found {madeinheaven_objects[n - 1]["item"]}!")
            madeinheaven_objects[n - 1]["item"] = None
    else:
        print(f"You found nothing.")