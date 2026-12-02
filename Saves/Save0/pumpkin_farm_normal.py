from pumpkin_planter import *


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
