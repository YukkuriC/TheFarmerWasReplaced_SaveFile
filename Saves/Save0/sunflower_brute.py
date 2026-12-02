from ALL import *


def should_continue():
    return num_items(Items.Power) < 100000


def plant_line():
    while should_continue():
        do_plant(Entities.Sunflower, 1)
        do_water(0.4)
        move(North)


for i in range(32):
    move(East)
    if not spawn_drone(plant_line):
        plant_line()
