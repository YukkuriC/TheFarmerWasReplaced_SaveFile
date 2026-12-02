from mover import goto

board = {}
mine = set()
solved = set()
to_solve = []
SIZE = 32


def hit(x, y):
    goto(x, y)
    if get_ground_type() == Grounds.Dynamite:
        dig()
    pos = (x, y)
    if pos not in board:
        board[pos] = measure()
    return board[pos]


def hit_range(x0, y0):
    targets = [(x0, y0)]
    while targets:
        pos = targets.pop()
        if pos in board:
            continue
        x, y = pos
        val = hit(x, y)
        if val == 0:
            solved.add(pos)
            for xx in range(x - 1, x + 2):
                if xx < 0 or xx >= SIZE:
                    continue
                for yy in range(y - 1, y + 2):
                    if yy < 0 or yy >= SIZE:
                        continue
                    pp = xx, yy
                    if pp not in board:
                        targets.append(pp)
        else:
            to_solve.append(pos)


def try_solve(pos):
    x, y = pos
    target = board[pos]
    exist_mine = 0
    todo = []

    for xx in range(x - 1, x + 2):
        if xx < 0 or xx >= SIZE:
            continue
        for yy in range(y - 1, y + 2):
            if yy < 0 or yy >= SIZE:
                continue
            if xx == x and yy == y:
                continue
            check = xx, yy
            if check in mine:
                exist_mine += 1
            elif check not in board:
                todo.append(check)

    if target == exist_mine:
        solved.add(pos)
        for xx, yy in todo:
            hit_range(xx, yy)
        return True
    elif exist_mine + len(todo) == target:
        solved.add(pos)
        for pp in todo:
            mine.add(pp)
            # goto(pp[0], pp[1])
            # place(Grounds.Dirt)
        return True
    else:
        to_solve.append(pos)


def solve_loop():
    global to_solve
    hit_range(SIZE // 2, SIZE // 2)
    while 1:
        changed = False
        this_turn, to_solve = to_solve, []
        for next in this_turn:
            if try_solve(next):
                changed = True
        if not changed:
            # check end
            ground = get_ground_type()
            if (ground == Grounds.Soot and measure() == None) or (
                ground != Grounds.Soot and ground != Grounds.Dynamite
            ):
                break
            # print('fuck')
            while 1:
                rp = (random() * SIZE) // 1, (random() * SIZE) // 1
                if rp in board or rp in mine:
                    continue
                break
            hit_range(rp[0], rp[1])


if __name__ == '__main__':
    solve_loop()
