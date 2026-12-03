from mover import goto
from meta import fork_returns

END = 114514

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
    p0 = (x0, y0)
    targets = [p0]
    while targets:
        pos = targets.pop()
        if pos in board and pos != p0:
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
        elif val == None:
            return END
        else:
            to_solve.append(pos)


def scan(pos):
    x, y = pos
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

    return board[pos] - exist_mine, todo


def try_solve(pos):
    left, todo = scan(pos)
    if left == 0:
        solved.add(pos)
        for xx, yy in todo:
            if hit_range(xx, yy) == END:
                return END
        return True
    elif left == len(todo):
        solved.add(pos)
        for pp in todo:
            mine.add(pp)
            # goto(pp[0], pp[1])
            # place(Grounds.Dirt)
        return True
    else:
        to_solve.append(pos)


def solve_loop(do_guess=False):
    global to_solve
    global board
    global mine
    global solved
    to_solve = []
    mine = set()
    solved = set()
    board = {}
    if hit_range(SIZE // 2, SIZE // 2) == END:
        return
    while 1:
        changed = False
        this_turn, to_solve = to_solve, []
        for next in this_turn:
            res = try_solve(next)
            if res == END:
                return
            elif res:
                changed = True
        if not changed:
            # check end
            ground = get_ground_type()
            if (ground == Grounds.Soot and measure() == None) or (
                ground != Grounds.Soot and ground != Grounds.Dynamite
            ):
                break

            # subset check
            # print("SUBSET")
            this_turn = to_solve[:]
            prescan = {}
            for c in this_turn:
                prescan[c] = scan(c)
            for pos1 in this_turn:
                x1, y1 = pos1
                left1, todo1 = prescan[pos1]
                todo1_set = set(todo1)
                for pos2 in this_turn:
                    x2, y2 = pos2
                    if abs(x1 - x2) > 2 or abs(y1 - y2) > 2:
                        continue
                    left2, todo2 = prescan[pos2]
                    if len(todo1) <= len(todo2):
                        continue

                    # check p1 includes p2
                    is_subset = True
                    for pp in todo2:
                        if pp not in todo1_set:
                            is_subset = False
                            break
                    if not is_subset:
                        continue

                    todo2_set = set(todo2)
                    diff = []
                    for pp in todo1:
                        if pp not in todo2_set:
                            diff.append(pp)
                    diff_count = left1 - left2

                    # all safe
                    if diff_count == 0:
                        for px, py in diff:
                            if hit_range(px, py) == END:
                                return
                        changed = True
                    # all mine
                    elif diff_count == len(diff):
                        for pp in diff:
                            mine.add(pp)
                        changed = True
            if changed:
                continue

            # print('fuck')
            if not do_guess:
                return
            while 1:
                rp = (random() * SIZE) // 1, (random() * SIZE) // 1
                if rp in board or rp in mine:
                    continue
                break
            if hit_range(rp[0], rp[1]) == END:
                return


if __name__ == '__main__':
    solve_loop()
