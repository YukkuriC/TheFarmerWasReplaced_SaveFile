from companion_plant import *


def dumb_harvest(x):
    for i in range(x):
        cache_move(East)
    while 1:
        if (get_pos_x() + get_pos_y()) % 2:
            if can_harvest():
                resolve_companion(Entities.Tree)
            do_plant(Entities.Tree, 1)
            cache_move(North)
        cache_move(North)


x = get_pos_x()
for i in range(1, 32):

    def task():
        dumb_harvest(i)

    spawn_drone(task)
dumb_harvest(0)
