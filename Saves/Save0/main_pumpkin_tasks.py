from ALL import *

TASKS = []
PP = list(range(1, S, 8))
PC = list(range(0, S, 8)) + list(range(7, S, 8))
for x in PP:
    for y in PP:
        if x == 9 and y == 9:
            TASKS.append(('sunflower', (x, y)))
        else:
            TASKS.append(('pumpkin', (x, y)))
for i in PC:
    TASKS.append(('row', i))
    TASKS.append(('col', i))


def gen_task(params):
    name, data = params
    task = try_call
    if name == 'row':

        def task(fork=None):
            plant_row_simple(data, fork)
    elif name == 'col':

        def task(fork=None):
            plant_col_simple(data, fork)
    elif name == 'pumpkin':

        def task(fork=None):
            build_pumpkin(data, 6, True, fork)
    elif name == 'sunflower':

        def task(fork=None):
            build_sunflower(data, 6, 6, fork)

    return task


if __name__ == '__main__':
    for_each_drone_reactive(TASKS, gen_task, False, True)
