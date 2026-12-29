from pyarco.arco_ugens import *

class Yin(Ugen):

    def __init__(self, input, minstep, maxstep, hopsize, address, chans=1):
        super().__init__(new_ugen_id(), "Yin", chans, A_RATE, "Uiiis",
                         None, None, 'input', input, "a",
                         'minstep', minstep, "f", 'maxstep', maxstep, "f",
                         'hopsize', hopsize, "f", 'address', address, "f")


def yin(input, minstep, maxstep, hopsize, address, chans=1):
    return Yin(input, minstep, maxstep, hopsize, address, chans)  # yin as a function
