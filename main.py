from player import show_player, create_player
from rooms import room_made_in_heaven, room_of_agony
from enemies import guard
from combat import start_combat

player = create_player()
show_player(player)

next_room = room_made_in_heaven(player)

if next_room == "Room of Agony":
    next_room2 = room_of_agony(player)