##No hardware here, so every rule can be tested on any computer.


def next_state(state, button):
    if state == "quest" and button == "white":
        return "level_clear"
    elif state == "quest" and button =="blue":
        return "go_to_camp"
    elif state == "ready_to_go" and button == "white":
        return "quest"
    elif state == "go_to_camp" and button == "white":
        return "refocus"
    elif state == "refocus" and button == "white":
        return "ready_to_go"
    elif state == "ready_to_go" and button == "blue":
        return "big_or_tired"
    elif state == "big_or_tired" and button == "blue":
        return "resting"
    elif state == "resting" and button == "white":
        return "quest"
    elif state == "resting" and button == "blue":
        return "end_day"
