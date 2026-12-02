from mover import *

size = 5


def work_cell():
    tick = 0
    fail_tick = None
    while 1:
        if get_entity_type() != Entities.Treasure:
            continue
        if use_item(
            Items.Weird_Substance, size * 2 ** (num_unlocked(Unlocks.Mazes) - 1)
        ):
            tick += 1
            fail_tick = None
        else:
            if fail_tick == None:
                fail_tick = tick
            elif fail_tick < tick + 3:
                harvest()
        tick += 1


def gold_main(target=None):
    clear()
    for i in range(4, -1, -1):
        for j in range(4, -1, -1):

            def task():
                for x in range(i):
                    move(East)
                for y in range(j):
                    move(North)
                work_cell()

            spawn_drone(task)
    while target == None or num_items(Items.Gold) < target:
        if get_entity_type() == Entities.Grass:
            plant(Entities.Bush)
            if not use_item(
                Items.Weird_Substance, size * 2 ** (num_unlocked(Unlocks.Mazes) - 1)
            ):
                return


if __name__ == '__main__':
    from wierd_farm import wierd_main

    while 1:
        gold_main()
        wierd_main(1000000)
