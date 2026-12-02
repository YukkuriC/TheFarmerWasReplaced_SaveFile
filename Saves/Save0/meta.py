def for_each_drone(targets, gen_task, wait=True, loop=False):
    drones = []
    while 1:
        for i in targets:
            task = gen_task(i)
            sub = spawn_drone(task)
            if sub:
                drones.append(sub)
            else:
                task()
        if wait:
            for d in drones:
                wait_for(d)
        if not loop:
            break


def for_each_drone_reactive(targets, gen_task, wait=True, loop=False):
    drones = []
    targets = list(targets)

    def test_new_task():
        global ptr
        while ptr < len(targets) and num_drones() < max_drones():
            task = gen_task(targets[ptr])
            ptr += 1
            if loop and not wait:
                ptr %= len(targets)
            drones.append(spawn_drone(task))

    while 1:
        ptr = 0
        while ptr < len(targets):
            task = gen_task(targets[ptr])
            ptr += 1
            if loop and not wait:
                ptr %= len(targets)
            task(test_new_task)
        if wait:
            for d in drones:
                wait_for(d)
        if not loop:
            break


def try_call(f=None):
    if f:
        f()


def fork(task, x=0, step=16, min_step=1):
    drones = []
    while step >= min_step:
        drones.append(spawn_drone(fork, task, x + step, step // 2, min_step))
        step //= 2
    task(x, step)
    for f in drones:
        wait_for(f)


def fork_returns(task, x=0, step=16, min_step=1):
    returns = {}
    while step >= min_step:
        fork_drones.append(
            spawn_drone(fork_returns, task, x + step, step // 2, min_step)
        )
        step //= 2
    returns[x] = task(x, step)
    for f in fork_drones:
        subdict = wait_for(f)
        for k in subdict:
            returns[k] = subdict[k]
    return returns


fork_drones = []
