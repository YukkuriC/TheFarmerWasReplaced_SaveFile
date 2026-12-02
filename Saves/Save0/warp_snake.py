S = get_world_size()

while 1:
    clear()
    change_hat(Hats.Dinosaur_Hat)
    while 1:
        next = measure()
        if next:
            warp(next[0], next[1])
        else:
            break
    do_a_flip()
