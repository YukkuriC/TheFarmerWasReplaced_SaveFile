from meta import fork


def dig_until(target, post=None):
    def task(x, step):
        # manual offset
        for i in range(x * 37):
            pass
        # deep down
        while get_ground_type() != target:
            dig()

        if post:
            post(x, step)

    fork(task)
