from mover import *

goto = warp


def apply_wierd(x, y):
    goto(x, y)
    use_item(Items.Weird_Substance)
    harvest()
    goto(x - 1, y)
    harvest()
    goto(x, y - 1)
    harvest()
    goto(x + 1, y)
    harvest()
    goto(x, y + 1)
    harvest()


def wierd_seq(sx, sy, dx, dy, target=None):
    goto(sx, sy)
    while target == None or num_items(Items.Weird_Substance) < target:
        apply_wierd(sx, sy)
        sx = (sx + dx) % S
        sy = (sy + dy) % S


def wierd_main(target=None):
    clear()
    x, y = 0, 0
    for i in range(32):

        def task():
            wierd_seq(x, y, 2, 1, target)

        if not spawn_drone(task):
            task()
        x -= 1
        y += 2


if __name__ == '__main__':
    wierd_main()
