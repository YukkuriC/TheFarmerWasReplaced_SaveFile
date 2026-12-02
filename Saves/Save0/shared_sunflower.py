# from mover import *
goto = warp

SHARED = shared()
SAFE_BUFFER = ('safe', None)
BUFFER_SIZE = 3


def lock():
    while SHARED['GIL']:
        continue
    SHARED['GIL'] = True


def unlock():
    SHARED['GIL'] = False


def count_working(delta):
    lock()
    SHARED['count'] += delta
    unlock()


def slave():
    global SHARED
    SHARED = shared()
    while SHARED['running']:
        slave_unit()


def slave_unit():
    task_queue = SHARED['tasks']
    if len(task_queue) <= BUFFER_SIZE:
        return
    lock()
    raw = task_queue.pop()
    unlock()
    task, params = raw
    if task == 'safe':
        lock()
        task_queue.append(SAFE_BUFFER)
        unlock()
    count_working(1)
    if task == 'plant':
        x, y = params
        goto(x, y)
        if get_ground_type() == Grounds.Grassland:
            till()
        if get_entity_type() != None:
            harvest()
        plant(Entities.Sunflower)
        if get_water() < 0.5:
            use_item(Items.Water)
        lock()
        SHARED['measure'][params] = measure()
        unlock()
    elif task == 'harvest':
        x, y = params
        goto(x, y)
        while not can_harvest():
            continue
        harvest()
    count_working(-1)


def master():
    SHARED['running'] = True
    SHARED['GIL'] = False
    SHARED['count'] = 0
    SHARED['tasks'] = []
    SHARED['measure'] = {}
    task_queue = SHARED['tasks']
    measure_map = SHARED['measure']
    for i in range(BUFFER_SIZE):
        task_queue.append(SAFE_BUFFER)

    def clear_tasks():
        while len(task_queue) > BUFFER_SIZE:
            slave_unit()
        while SHARED['count'] > 0:
            pass
        SHARED['count'] = 0

    while 1:
        for i in range(32):
            for j in range(32):
                task_queue.append(('plant', (i, j)))
        for i in range(max_drones() - 1):
            spawn_drone(slave)
        clear_tasks()
        layers = [[], [], [], [], [], [], [], [], []]  # 15 - 7
        lock()
        for k in measure_map:
            layers[measure_map[k] - 7].append(k)
        unlock()
        for target in range(15, 6, -1):
            layer = []
            lock()
            layer = layers[target - 7]
            for k in layer:
                task_queue.append(('harvest', k))
            unlock()
            clear_tasks()


if __name__ == '__main__':
    clear()
    master()
