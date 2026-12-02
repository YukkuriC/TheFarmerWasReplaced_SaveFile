from mover import *
from meta import *


def snake_loop():
    change_hat(Hats.Straw_Hat)
    goto(0, 0)
    change_hat(Hats.Dinosaur_Hat)
    S = get_size()
    while 1:
        if not cache_move(East):
            return
        for x in range(S / 2):
            for i in range(S - 2):
                if not cache_move(East):
                    return
            if not cache_move(North):
                return
            for i in range(S - 2):
                if not cache_move(West):
                    return
            cache_move(North)
        if not cache_move(West):
            return
        for i in range(S - 1):
            if not cache_move(South):
                return


if __name__ == '__main__':
    while 1:
        snake_loop()
