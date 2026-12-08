from player import show_player, create_player
from rooms import room_made_in_heaven, room_of_agony
player = create_player()
show_player(player)
next_room = room_made_in_heaven(player)
if next_room == "Room of Agony":
    next_room2 = room_of_agony(player)
#dif next_room2 == "Hall of Judgement":