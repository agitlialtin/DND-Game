from player import show_player, create_player
from rooms import room_made_in_heaven, room_of_agony, hall_of_judgement, secret_room, boss_room
from enemies import guard
from combat import start_combat
from title import logo


logo()



player = create_player()
show_player(player)

input("Press [ENTER] to begin...\n"
      "")

current_room = "Made in Heaven"
while current_room != "":
    if current_room == "Made in Heaven":
        current_room = room_made_in_heaven(player)
    elif current_room == "Room of Agony":
        current_room = room_of_agony(player)
    elif current_room == "Hall of Judgement":
        current_room = hall_of_judgement(player)
    elif current_room == "Secret Room":
        current_room = secret_room(player)
    elif current_room == "Boss Room":
        current_room = boss_room(player)

        
