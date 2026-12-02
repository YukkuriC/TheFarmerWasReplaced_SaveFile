from mover import goto
from meta import fork, wait_fork

jump(Unlocks.Dynamite)
while get_ground_type() != Grounds.Dynamite:
    dig()

base_z = get_pos_z()


def clear_ground(x, i):
    for i in range(32):
        goto(x, i)
        while get_pos_z() > base_z:
            dig()
    wait_fork()


fork(clear_ground)
wait_fork()

from minesweep_lib import solve_loop

solve_loop()
