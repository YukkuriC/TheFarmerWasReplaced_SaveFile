from mover import goto
from minesweep_lib import solve_loop
from dig_lib import dig_until

jump(Unlocks.Dynamite)

while 1:
    cx = get_pos_x()

    def clear_ground(x, i):
        base_z = get_pos_z()
        cy = get_pos_y()
        xx = (x + cx) % 32
        for i in range(32):
            goto(xx, (cy + i) % 32)
            while get_pos_z() > base_z:
                dig()

    dig_until(Grounds.Dynamite, clear_ground)
    solve_loop()
