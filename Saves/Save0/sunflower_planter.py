from mover import *
from planter import *
from meta import *


def build_sunflower(offset, x=6, y=6, fork=None):
    petal_grps = {}

    def add_measure():
        m = measure()
        if not m in petal_grps:
            petal_grps[m] = set()
        petal_grps[m].add(pos)

    for i in range(x):
        for j in range(y):
            if i % 2:
                j = y - 1 - j
            px, py = (i + offset[0], j + offset[1])
            pos = px, py
            try_call(fork)
            goto(px, py)
            do_plant(Entities.Sunflower, True, False)
            do_water()
            add_measure()

    counts = x * y

    def harvest_loop():
        def harvest_unit():
            for m in range(15, 6, -1):
                if not m in petal_grps:
                    continue
                while len(petal_grps[m]):
                    for target in list(petal_grps[m]):
                        x, y = target
                        try_call(fork)
                        goto(x, y)
                        if can_harvest():
                            harvest()
                            petal_grps[m].remove(target)
                            global counts
                            counts -= 1
                            if counts < 10:
                                return
                        elif get_entity_type() != Entities.Sunflower:
                            do_plant(Entities.Sunflower, True, False)
                            do_water()
                            add_measure()
                            return True
                        else:
                            do_water()
                            if random() < 0.5:
                                use_item(Items.Fertilizer)

        while harvest_unit():
            pass

    harvest_loop()


if __name__ == '__main__':
    build_sunflower((1, 1))
