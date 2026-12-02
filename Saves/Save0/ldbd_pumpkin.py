from pumpkin_planter import *


def should_continue():
    return num_items(Items.Pumpkin) < 200000000


def build_pumpkin_xy(offset, x, y):
    invalid_pos = set()
    for i in range(x):
        for j in range(y):
            if i % 2:
                j = y - 1 - j
            invalid_pos.add((i + offset[0], j + offset[1]))
    while invalid_pos:
        for target in list(invalid_pos):
            if not should_continue():
                return True
            x, y = target
            goto(x, y)
            if handle_pumpkin():
                invalid_pos.remove(target)
            elif not can_harvest() and len(invalid_pos) < 2:
                use_item(Items.Fertilizer)


def build_unit(x, y):
    def task():
        build_pumpkin_xy((x, y + 3), 6, 3)

    while 1:
        side = spawn_drone(task)
        if build_pumpkin_xy((x, y), 6, 3):
            return True
        wait_for(side)
        harvest()


if __name__ == '__main__':
    for i in range(4):
        for j in range(4):
            if i or j:

                def task():
                    build_unit(i * 7, j * 7)

                spawn_drone(task)
    build_unit(0, 0)
