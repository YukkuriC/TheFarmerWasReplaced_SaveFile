from pumpkin_planter import *


def build_pumpkin_xy(offset, x, y):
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


if __name__ == '__main__':
    # while num_items(Items.Pumpkin) < 200000000:
    while 1:
        drones = []
        for i in range(8):
            for j in range(4):
                if i or j:

                    def task():
                        build_pumpkin_xy((i * 4, j * 8), 4, 8)

                    drones.append(spawn_drone(task))
        build_pumpkin_xy((0, 0), 4, 8)
        for d in drones:
            wait_for(d)
        harvest()
