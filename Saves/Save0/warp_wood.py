from ALL import *


def resolve_companion(require_type):
    if get_entity_type() != require_type:
        return
    mx = get_pos_x()
    my = get_pos_y()
    raw = get_companion()
    if not raw:
        return goto_t(mypos)
    type, pos = raw
    warp(pos[0], pos[1])
    do_plant(type, 1)
    warp(mx, my)


def dumb_harvest(x):
    for i in range(x):
        cache_move(East)
    while 1:
        if (get_pos_x() + get_pos_y()) % 2:
            if can_harvest():
                resolve_companion(Entities.Tree)
            do_plant(Entities.Tree, 1)
            warp(get_pos_x(), (get_pos_y() + 1) % S)
        warp(get_pos_x(), (get_pos_y() + 1) % S)


x = get_pos_x()
for i in range(1, 32):

    def task():
        dumb_harvest(i)

    spawn_drone(task)
dumb_harvest(0)
