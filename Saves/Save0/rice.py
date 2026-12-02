from mover import *
from meta import fork

# goto=warp


def down(x, step):
    # manual offset
    for i in range(x * 100):
        pass
    # deep down
    goto(0, 0)
    while get_ground_type() != Grounds.Clay:
        dig()


def cycle(x, step):
    # loop 2 layers
    for i in range(32):
        goto(x, i)
        while get_ground_type() != Grounds.Clay:
            dig()
        plant(Entities.Rice)
    for i in range(32):
        goto(x, i)
        while not can_harvest():
            pass
        harvest()
        dig()
        plant(Entities.Rice)
    for i in range(32):
        goto(x, i)
        while not can_harvest():
            pass
        harvest()


clear()
jump(Unlocks.Rice)
while 1:
    fork(down)
    fork(cycle)
