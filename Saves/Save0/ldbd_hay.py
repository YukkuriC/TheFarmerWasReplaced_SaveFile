from companion_plant import *


def dumb_harvest(x):
    for i in range(x):
        cache_move(East)
    while num_items(Items.Hay) < 2000000000:
        for i in range(32):
            resolve_companion(Entities.Grass)
            harvest()
            # do_plant(Entities.Grass)
            cache_move(North)


x = get_pos_x()
for i in range(1, 32):

    def task():
        dumb_harvest(i)

    spawn_drone(task)
dumb_harvest(0)
