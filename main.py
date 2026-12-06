from player import show_player, create_player
from enemies import guard
from combat import start_combat


player = create_player()
show_player(player)

start_combat(player, guard) #deneme amaçlı koydum
