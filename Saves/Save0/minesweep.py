from mover import goto
from meta import fork

jump(Unlocks.Dynamite)
if get_ground_type() != Grounds.Dynamite:
    while get_ground_type() != Grounds.Dynamite:
        dig()

    base_z = get_pos_z()

    def clear_ground(x, i):
        cy = get_pos_y()
        for i in range(32):
            goto(x, (cy + i) % 32)
            while get_pos_z() > base_z:
                dig()

    fork(clear_ground)

from minesweep_lib import solve_loop

solve_loop()
