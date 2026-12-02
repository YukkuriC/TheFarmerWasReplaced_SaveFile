from mover import *
from meta import *


def plant_all_cactus():
    def gen_task(row):
        def task():
            goto(None, row)
            for i in range(S):
                if get_ground_type() != Grounds.Soil:
                    till()
                plant(Entities.Cactus)
                move(East)

        return task

    for_each_drone(range(S), gen_task)


def plant_all_cactus_forced(target=1):
    def gen_task(row):
        def task():
            goto(None, row)
            for i in range(S):
                if get_ground_type() != Grounds.Soil:
                    till()
                while 1:
                    plant(Entities.Cactus)
                    if measure() == target:
                        break
                    else:
                        harvest()
                if i != S - 1:
                    move(East)
            while not can_harvest():
                pass

        return task

    for_each_drone(range(S), gen_task)


def plant_all_cactus_f2():
    def gen_task(row):
        targets = {0: 2, 1: 3, 2: 3, 3: 4, 4: 4, 5: 4, 6: 4, 7: 3, 8: 3, 9: 2}

        def task():
            goto(None, row)
            for i in range(S):
                if get_ground_type() != Grounds.Soil:
                    till()
                while 1:
                    plant(Entities.Cactus)
                    score = measure()
                    if targets[score] > 0:
                        targets[score] -= 1
                        break
                    else:
                        harvest()
                if i != S - 1:
                    move(East)
            sort_row(row)

        return task

    for_each_drone(range(S), gen_task)


def sort_bi(func_go, dir1, dir2):
    CACHE = {}

    def measure_cache(i):
        if not i in CACHE:
            func_go(i)
            CACHE[i] = measure()
        return CACHE[i]

    def measure_offset(i, o):
        t = i + o
        if not t in CACHE:
            func_go(i)
            if o > 0:
                CACHE[t] = measure(dir1)
            else:
                CACHE[t] = measure(dir2)
        return CACHE[t]

    def cache_swap(i, o):
        CACHE[i], CACHE[i + o] = CACHE[i + o], CACHE[i]
        func_go(i)
        if o > 0:
            swap(dir1)
        else:
            swap(dir2)

    while 1:
        swapped = False
        for left in range(S - 1):
            this = measure_cache(left)
            next = measure_offset(left, 1)
            if this > next:
                cache_swap(left, 1)
                swapped = True
        if not swapped:
            break

        swapped = False
        for right in range(S - 1, 0, -1):
            this = measure_cache(right)
            prev = measure_offset(right, -1)
            if this < prev:
                cache_swap(right, -1)
                swapped = True
        if not swapped:
            break


def sort_row(y):
    def go(x):
        goto(x, y)

    return sort_bi(go, East, West)


def sort_col(x):
    def go(y):
        goto(x, y)

    return sort_bi(go, North, South)


def sort_all_cactus():
    def gen_task(i):
        def task():
            sort_row(i)

        return task

    for_each_drone(range(S), gen_task)

    def gen_task(i):
        def task():
            sort_col(i)

        return task

    for_each_drone(range(S), gen_task)


if __name__ == '__main__':
    # clear()
    while 1:
        plant_all_cactus_f2()
        sort_all_cactus_row()
        harvest()
