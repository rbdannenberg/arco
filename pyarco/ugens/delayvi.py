from pyarco.arco_ugens import *

# delayvi.py - constructor implementation

def delayvi(input, delay, maxdelay, chans=None):
    chans = max_chans(chans, input, delay, maxdelay)
    return Ugen(new_ugen_id(), "Delayvi", chans, A_RATE, "UUf", None, None,
                'input', input, "a", 'delay', delay, "abc",
                'maxdelay', maxdelay, "f")

