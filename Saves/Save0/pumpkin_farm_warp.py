from pumpkin_planter import *


def build_pumpkin_xy(offset, x, y, do_harvest=True):
    invalid_pos = set()
    for i in range(x):
        for j in range(y):
            if i % 2:
                j = y - 1 - j
            invalid_pos.add((i + offset[0], j + offset[1]))
    while invalid_pos:
        for target in list(invalid_pos):
            x, y = target
            warp(x, y)
            if handle_pumpkin():
                invalid_pos.remove(target)
            elif not can_harvest() and len(invalid_pos) < 3:
                use_item(Items.Fertilizer)
    if do_harvest:
        harvest()


def build_unit(x, y):
    def task():
        build_pumpkin_xy((x, y + 3), 6, 3, False)

    while 1:
        side = spawn_drone(task)
        build_pumpkin_xy((x, y), 6, 3, False)
        wait_for(side)
        harvest()


if __name__ == '__main__':
    for i in range(3, -1, -1):
        for j in range(4):
            if i or j:

                def task():
                    build_unit(i * 8, j * 8)

                spawn_drone(task)
    build_unit(0, 0)
