from cactus_planter import *

if __name__ == '__main__':
    while num_items(Items.Cactus) < 1000000000:
        plant_all_cactus_forced()
        harvest()
