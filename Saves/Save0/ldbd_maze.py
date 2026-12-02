from mover import *

size = 5


def work_cell():
    tick = 0
    fail_tick = None
    while num_items(Items.Gold) < 9863168:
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
            elif fail_tick < tick + 2:
                harvest()
        tick += 1


for i in range(4, -1, -1):
    for j in range(4, -1, -1):

        def task():
            for x in range(i):
                move(East)
            for y in range(j):
                move(North)
            work_cell()

        spawn_drone(task)

while num_items(Items.Gold) < 9863168:
    if get_entity_type() == Entities.Grass:
        plant(Entities.Bush)
        use_item(Items.Weird_Substance, size * 2 ** (num_unlocked(Unlocks.Mazes) - 1))
