"""The quest console's rules: which state comes next when a button is pressed.

No hardware here, so every rule can be tested on any computer.
"""

def next_state(state, button):
    if state == "quest" and button == "white":
        return "level_clear"
    elif state == "quest" and button =="blue":
        return "go_to_camp"
    elif state == "ready_to_go" and button == "white":
        return "quest"
