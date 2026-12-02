from mover import *
from meta import *

SOIL_TARGETS = [Entities.Carrot, Entities.Pumpkin, Entities.Cactus, Entities.Sunflower]


def handle_land(type):
    need_soil = type in SOIL_TARGETS
    is_soil = get_ground_type() == Grounds.Soil
    if need_soil != is_soil:
        till()


def do_plant(type, forced=False, do_harvest=True):
    if do_harvest and can_harvest():
        harvest()
    if forced and get_entity_type() != type:
        handle_land(type)
        if can_harvest():
            harvest()
        if type != Entities.Grass:
            plant(type)


def do_water(threshold=0.75):
    if get_water() < threshold:
        use_item(Items.Water)


def decide_type_simple():
    t = (get_cache_x() + get_cache_y()) % 3
    if t == 0:
        return Entities.Carrot
    elif t >= 2:
        return Entities.Tree
    return Entities.Grass


def plant_row_simple(y, fork):
    goto(None, y)
    for i in range(S):
        try_call(fork)
        do_plant(decide_type_simple(), True)
        do_water()
        cache_move(East)


def plant_col_simple(x, fork):
    goto(x, None)
    for i in range(S):
        try_call(fork)
        do_plant(decide_type_simple(), True)
        do_water()
        cache_move(North)


if __name__ == '__main__':
    plant_row_simple(0)
