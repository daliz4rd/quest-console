"""Remembers which quest is loaded and how far each quest has got.

No hardware here, so every rule can be tested on any computer.
"""

def flag_posts_cleared(memory_card):
    quest_name = memory_card["loaded"]
    cleared = memory_card["cleared"][quest_name]
    return cleared
