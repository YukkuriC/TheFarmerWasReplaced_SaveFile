S = get_world_size()
FLIP_DIR = {
    East: West,
    West: East,
    North: South,
    South: North,
}
CACHE_POS = [None, None]
CACHE_DIR = {
    East: 0,
    West: 0,
    North: 1,
    South: 1,
}


def reset_size(s):
    global S
    S = s
    set_world_size(s)


def get_size():
    return S


def cache_move(dir):
    if move(dir):
        CACHE_POS[CACHE_DIR[dir]] = None
        return True


def get_cache_idx(idx, getter):
    def inner():
        if CACHE_POS[idx] == None:
            CACHE_POS[idx] = getter()
        return CACHE_POS[idx]

    return inner


get_cache_x = get_cache_idx(0, get_pos_x)
get_cache_y = get_cache_idx(1, get_pos_y)


def get_cache_pos():
    return get_cache_x(), get_cache_y()


def iter(unit, d1=East, d2=North):
    for y in range(S):
        for x in range(S):
            unit()
            if x < S - 1:
                cache_move(d1)
        cache_move(d2)


def goto_axis(x, getter, positive):
    myx = getter()
    dist, dir = abs(x - myx), positive
    if x < myx:
        dir = FLIP_DIR[dir]
    if dist > S / 2:
        dist = S - dist
        dir = FLIP_DIR[dir]
    for i in range(dist):
        cache_move(dir)


def goto(x, y):
    if x != None:
        goto_axis(x, get_cache_x, East)
    if y != None:
        goto_axis(y, get_cache_y, North)


def goto_t(pos):
    return goto(pos[0], pos[1])


if __name__ == '__main__':
    goto(0, 5)
