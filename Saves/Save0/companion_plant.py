from mover import *
from planter import *


def resolve_companion(require_type):
    if get_entity_type() != require_type:
        return
    mypos = get_cache_pos()
    raw = get_companion()
    if not raw:
        return goto_t(mypos)
    type, pos = raw
    goto_t(pos)
    do_plant(type, 1)
    goto_t(mypos)
