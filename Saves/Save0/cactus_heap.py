from mover import *


def zigzag():
    for i in range(2 * S - 1):
        for x in range(i + 1):
            y = i - x
            if i % 2:
                x, y = y, x
            warp(x, y)
            while not spawn_drone(heap):
                pass


def heap():
    x, y = get_cache_pos()
    # plant cactus
    if get_ground_type() == Grounds.Grassland:
        till()
    plant(Entities.Cactus)
    mynum = measure()
    while 1:
        if x > 0 and mynum < measure(West):
            swap(West)
            move(West)
            x -= 1
        elif y > 0 and mynum < measure(South):
            swap(South)
            move(South)
            y -= 1
        else:
            break


clear()
zigzag()
