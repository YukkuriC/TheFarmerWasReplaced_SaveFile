from ALL import *


def should_continue():
    return num_items(Items.Power) < 100000


def plant_line():
    x, y = get_cache_pos()
    while should_continue():
        do_plant(Entities.Sunflower, 1)
        do_water()
        warp(x, (y - 1) % S)
        y -= 1


for i in range(32):
    move(East)
    if not spawn_drone(plant_line):
        plant_line()
