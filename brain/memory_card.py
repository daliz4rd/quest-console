"""Remembers which quest is loaded and how far each quest has got.

No hardware here, so every rule can be tested on any computer.
"""
import json

def flag_posts_cleared(memory_card):
    quest_name = memory_card["loaded"]
    if(quest_name not in memory_card["cleared"]):
        return 0
    cleared = memory_card["cleared"][quest_name]
    return cleared

def next_flag_post(cartridge, memory_card):
    cleared = flag_posts_cleared(memory_card)
    if (len(cartridge["flag_posts"]) == cleared):
        return None
    else:
        next_post = cartridge["flag_posts"][cleared]
        return next_post

def read_memory_card(path):
    with open(path) as file:
        return json.load(file)
