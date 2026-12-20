"""The quest console's rules: which state comes next when a button is pressed.

No hardware here, so every rule can be tested on any computer.
"""

def next_state(state, button, more_steps=True):
    if state == "flag_post" and button == "white":
        return "level_clear"
    elif state == "flag_post" and button == "blue":
        return "go_to_camp"
    elif state == "level_clear" and button == "blue":
        return "go_to_camp"
    elif state == "go_to_camp" and button == "white":
        return "refocus"
    elif state == "go_to_camp" and button == "blue":
        return "big_or_tired"
    elif state == "refocus" and button == "white":
        return "ready_to_go"
    elif state == "refocus" and button == "blue":
        return "resting"
    elif state == "ready_to_go" and button == "white":
        return "flag_post"
    elif state == "ready_to_go" and button == "blue":
        return "big_or_tired"
    elif state == "big_or_tired" and button == "white":
        return "flag_post_smaller"
    elif state == "big_or_tired" and button == "blue":
        return "resting"
    elif state == "resting" and button == "white":
        return "flag_post"
    elif state == "resting" and button == "blue":
        return "end_day"
    elif state == "quest_complete" and button == "blue":
        return "end_day"
    elif state == "quest_complete" and button == "white":
        return "quote_jukebox"
    elif state == "quote_jukebox" and button == "white":
        return "quote_jukebox"
    elif state == "quote_jukebox" and button == "blue":
        return "end_day"
    elif state == "level_clear" and button == "white" and more_steps:
        return "flag_post"
    elif state == "level_clear" and button == "white" and not more_steps:
        return "quest_complete"
    elif state == "flag_post_smaller" and button == "white":
        return "flag_post"
    elif state == "flag_post_smaller" and button == "blue":
        return "go_to_camp"
    else:
        return state
