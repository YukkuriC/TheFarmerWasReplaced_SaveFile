from mover import *
# goto=warp

heights = {}


def cycle(x, step):
    # fork
    while step > 0:
        spawn_drone(cycle, x + step, step // 2)
        step //= 2
    first_till = True
    for z in range(151):
        for i in range(32):
            goto(x, i)
            place(Grounds.Dirt)


clear()
cycle(0, 16)
