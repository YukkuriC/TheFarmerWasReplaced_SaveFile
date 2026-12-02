from planter import *
from mover import *


def in_maze():
    t = get_entity_type()
    return t == Entities.Treasure or t == Entities.Hedge


def gen_maze(size=S):
    if not in_maze():
        do_plant(Entities.Bush, True)
    use_item(Items.Weird_Substance, size * 2 ** (num_unlocked(Unlocks.Mazes) - 1))


def upgrade_maze(size=S):
    if get_entity_type() != Entities.Treasure:
        return False
    return use_item(
        Items.Weird_Substance, size * 2 ** (num_unlocked(Unlocks.Mazes) - 1)
    )


DIR_MAP = {North: (0, 1), East: (1, 0), South: (0, -1), West: (-1, 0)}

SHARED = shared()
SHARED['conn'] = {}
CONN_MAP = SHARED['conn']


def update_conn():
    src = get_cache_pos()
    if not src in CONN_MAP:
        CONN_MAP[src] = set()
    for dir in DIR_MAP:
        if can_move(dir):
            CONN_MAP[src].add(dir)


def offseted(src, dir):
    tx, ty = DIR_MAP[dir]
    return tx + src[0], ty + src[1]


def scan_maze():
    visited = set()

    def dfs():
        src = get_cache_pos()
        update_conn()
        visited.add(src)
        for dir in CONN_MAP[src]:
            tar = offseted(src, dir)
            if tar in visited:
                continue
            goto_t(tar)
            dfs()
            goto_t(src)

    dfs()


def ideal_dir(mypos, target):
    dx = target[0] - mypos[0]
    dy = target[1] - mypos[1]
    if abs(dx) >= abs(dy):
        if dx > 0:
            return East
        else:
            return West
    else:
        if dy > 0:
            return North
        else:
            return South


def solve_maze(target, is_goal=True):
    # bfs
    mypos = get_cache_pos()
    if mypos == target:
        return [mypos]
    root = {}
    visited = set()
    queue = [mypos]
    reached = False
    while queue and not reached:
        if is_goal and target != measure():
            return []
        if not in_maze():
            return [mypos]
        src = queue.pop()
        visited.add(src)
        seq = list(CONN_MAP[src])
        ideal = ideal_dir(mypos, target)
        if ideal in seq:
            seq.remove(ideal)
            seq.insert(0, ideal)
        for dir in seq:
            dst = offseted(src, dir)
            if dst in visited:
                continue
            root[dst] = src
            if dst == target:
                reached = True
                break
            else:
                queue.insert(0, dst)

    if not reached:
        return []

    # recover path
    ptr = target
    res = []
    while ptr != mypos:
        res.insert(0, ptr)
        ptr = root[ptr]
    return res


def move_to_maze(target, custom=False):
    seq = solve_maze(target, not custom)
    if not seq:
        return True
    for p in seq:
        goto_t(p)
        update_conn()
        if not custom and target != measure():
            return True


def maze_loop(size=S):
    last_fail = 0
    tick = 0

    def try_loop():
        if move_to_maze(measure()):
            return True
        return upgrade_maze(size)

    while 1:
        if try_loop():
            last_fail = tick + 1
        elif last_fail <= tick - 2:
            harvest()
            return
        tick += 1


if __name__ == '__main__':
    gen_maze()
    scan_maze()
    for i in range(4):
        for j in range(8):

            def sub():
                global CONN_MAP
                SHARED = shared()
                CONN_MAP = SHARED['conn']
                # move_to_maze((i*8,j*4),True)
                maze_loop()

            if not spawn_drone(sub):
                sub()
