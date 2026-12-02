from mover import *
from meta import fork
# goto=warp

heights = {}


def cycle(x, step):
    while 1:
        for i in range(32):
            goto(x, i)
            dig()


clear()
jump(Unlocks.Coal)
fork(cycle)
