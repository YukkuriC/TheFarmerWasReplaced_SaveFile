from mover import *
from meta import fork, wait_fork
# goto = warp


def clean_plain(x, step):
    # clear field
    for i in range(32):
        goto(x, i)
        while get_ground_type() != Grounds.Mushroom:
            dig()


def dig_x(x, step):
    goto(x, 0)
    dig()


def dig_y(y, step):
    goto(0, y)
    dig()


def push_y(x, step):
    goto(x, 0)
    dig()
    for start_y in range(1, 32):
        goto(x, start_y)
        y = start_y
        for y in range(start_y, 0, -1):
            goto(x, y)
            push(South)


def push_x(y, step):
    goto(0, y)
    dig()
    for start_x in range(1, 32):
        goto(start_x, y)
        x = start_x
        for x in range(start_x, 0, -1):
            goto(x, y)
            push(West)


clear()
jump(Unlocks.Mushrooms)
for func in [clean_plain, dig_x, push_y, dig_y, push_x]:
    fork(func)
    wait_fork()
