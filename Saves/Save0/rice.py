from mover import *
from meta import fork
from dig_lib import dig_until

# goto=warp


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
    goto(0, 0)
    dig_until(Grounds.Clay)
    fork(cycle)
