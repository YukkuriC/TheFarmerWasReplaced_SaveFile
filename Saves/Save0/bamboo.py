from mover import *
from meta import fork
# goto=warp

heights = {}


def cycle(x, step):
    # fork
    while step > 1:
        spawn_drone(cycle, x + step, step // 2)
        step //= 2
    first_till = True
    while 1:
        # plant first
        for i in range(32):
            goto(x, i)
            if first_till:
                till()
            plant(Entities.Bamboo)
            heights[i] = measure()
        goto(x + 1, 0)
        first_till = False
        # 3-iter cut
        for loop in range(3):
            for i in range(32):
                goto(x + 1, i)
                old_height = heights[i]
                hover(old_height)
                goto(x, i)
                heights[i] = measure()
                goto(x + 1, i)
        # harvest
        hover(0)
        for i in range(32):
            goto(x, i)


clear()
fork(cycle, 0, 16, 2)
