from cactus_planter import *

if __name__ == '__main__':
    while num_items(Items.Cactus) < 33554432:
        plant_all_cactus_forced()
        harvest()
