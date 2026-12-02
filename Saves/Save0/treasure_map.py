from mover import *
from meta import fork, wait_fork

inst_actions = {
    'N': North,
    'S': South,
    'W': West,
    'E': East,
}


def collapse_layer(seq):
    routes = {}
    x, y = 0, 0
    routes[x, y] = ''
    for i in seq:
        old_route = routes[x, y]
        if i == 'N':
            y -= 1
        elif i == 'S':
            y += 1
        elif i == 'W':
            x -= 1
        elif i == 'E':
            x += 1
        if (x, y) in routes:
            continue
        routes[x, y] = old_route + i
    return routes[x, y]


clear()
jump(Unlocks.Treasure_Map)


def loop():
    def cycle(x, i):
        for i in range(100 * i):
            pass
        while get_ground_type() != Grounds.Basalt:
            dig()
        target = get_pos_z()
        pos = measure()
        goto(pos[0], pos[1])
        for i in range(100 * i):
            pass
        while get_pos_z() > target:
            dig()

    fork(cycle)
    wait_fork()
    fail_count = 10
    while get_ground_type() != Grounds.Treasure_Map:
        dig()
        fail_count += 1
        if fail_count > 20:
            # retry
            return

    path = measure()
    while path:
        if path[0] == 'D':
            dig()
            path = path[1:]
        else:
            for sep_pos in range(len(path)):
                if path[sep_pos] == 'D':
                    break
            if path[sep_pos] != 'D':
                sep_pos = len(path)
            layer = path[:sep_pos]
            path = path[sep_pos:]
            layer = collapse_layer(layer)
            for i in layer:
                move(inst_actions[i])

    harvest()


while 1:
    loop()
