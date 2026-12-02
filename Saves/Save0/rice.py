from mover import *
from meta import fork, wait_fork
# goto=warp


def cycle(x, step):
    # manual offset
    for i in range(x * 100):
        pass
    # deep down
    goto(0, 0)
    while get_ground_type() != Grounds.Clay:
        dig()
    # loop 2 layers
    for loop in range(2):
        # spread prepare clay
        for i in range(32):
            goto(x, i)
            while get_ground_type() != Grounds.Clay:
                dig()
        # rice
        for i in range(32):
            goto(x, i)
            plant(Entities.Rice)
        for i in range(32):
            goto(x, i)
            while not can_harvest():
                pass
            harvest()
    # wait my children
    wait_fork()


clear()
jump(Unlocks.Rice)
while 1:
    fork(cycle)
