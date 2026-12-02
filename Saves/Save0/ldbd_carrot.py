from companion_plant import *


def dumb_harvest(x):
    for i in range(x):
        cache_move(East)

    def unit():
        resolve_companion(Entities.Carrot)
        harvest()
        do_plant(Entities.Carrot, 1)
        do_water()
        cache_move(North)

    cnt = num_items(Items.Carrot)
    while cnt < 2000000000:
        if cnt < 1500000000:
            size = 100
        elif cnt < 1900000000:
            size = 32
        else:
            size = 1
        for i in range(size):
            unit()
        cnt = num_items(Items.Carrot)


x = get_pos_x()
for i in range(1, 32):

    def task():
        dumb_harvest(i)

    spawn_drone(task)
dumb_harvest(0)
