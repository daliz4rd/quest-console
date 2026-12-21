"""Reads quest cartridges and checks every flag post before the device uses it.

No hardware here, so every check can be tested on any computer.
"""
def step_is_ok(step):
    if("|" in step):
        return False
    elif(len(step) <= 28):
        return True
    else:
        return False
