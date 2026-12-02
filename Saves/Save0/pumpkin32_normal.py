from pumpkin_planter import *

if __name__ == '__main__':
    # while num_items(Items.Pumpkin) < 200000000:
    while 1:
        drones = []
        for i in range(8):
            for j in range(4):
                if i or j:

                    def task():
                        build_pumpkin_xy((i * 4, j * 8), 4, 8, False)

                    drones.append(spawn_drone(task))
        build_pumpkin_xy((0, 0), 4, 8, False)
        for d in drones:
            wait_for(d)
        harvest()
