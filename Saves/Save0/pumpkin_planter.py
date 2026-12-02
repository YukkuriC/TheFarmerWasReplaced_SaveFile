from planter import *
from mover import *
from meta import *


def handle_pumpkin():
    handle_land(Entities.Pumpkin)
    t = get_entity_type()
    if can_harvest():
        if t == Entities.Pumpkin:
            return 1
        harvest()
    if t != Entities.Pumpkin:
        plant(Entities.Pumpkin)
    do_water()


def build_pumpkin(offset, size=6, do_harvest=True, fork=None):
    invalid_pos = set()
    for i in range(size):
        for j in range(size):
            if i % 2:
                j = size - 1 - j
            invalid_pos.add((i + offset[0], j + offset[1]))
    while invalid_pos:
        for target in list(invalid_pos):
            x, y = target
            try_call(fork)
            goto(x, y)
            if handle_pumpkin():
                invalid_pos.remove(target)
    if do_harvest:
        harvest()


def build_pumpkin_xy(offset, x, y, do_harvest=True, fork=None):
    invalid_pos = set()
    for i in range(x):
        for j in range(y):
            if i % 2:
                j = y - 1 - j
            invalid_pos.add((i + offset[0], j + offset[1]))
    while invalid_pos:
        for target in list(invalid_pos):
            x, y = target
            try_call(fork)
            goto(x, y)
            if handle_pumpkin():
                invalid_pos.remove(target)
    if do_harvest:
        harvest()


if __name__ == '__main__':
    build_pumpkin((0, 0))
