from companion_plant import *


def dumb_harvest(x):
    for i in range(x):
        cache_move(East)

    def unit():
        if (get_pos_x() + get_pos_y()) % 2:
            if can_harvest():
                resolve_companion(Entities.Tree)
            do_plant(Entities.Tree, 1)
            cache_move(North)
        cache_move(North)

    cnt = num_items(Items.Wood)
    while cnt < 10000000000:
        if cnt < 9800000000:
            size = 100
        elif cnt < 9990000000:
            size = 32
        else:
            size = 1
        for i in range(size):
            unit()
        cnt = num_items(Items.Wood)


x = get_pos_x()
for i in range(1, 32):

    def task():
        dumb_harvest(i)

    spawn_drone(task)
dumb_harvest(0)
