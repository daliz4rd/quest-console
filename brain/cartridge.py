"""Reads quest cartridges and checks every flag post before the device uses it.

No hardware here, so every check can be tested on any computer.
"""
import json

def step_is_ok(step):
    top_line, bottom_line = split_step(step)
    if("|" in step):
        return False
    elif(not step.isprintable()):
        return False
    elif(len(step.strip())== 0):
        return False
    elif(len(bottom_line) > 14):
        return False
    elif(len(step) <= 28):
        return True
    else:
        return False

def split_step(step):
    top_line = ""
    bottom_line = ""
    words = step.split()
    for word in words:
        longer = (top_line + " " + word).strip()
        if len(longer) <= 14 and len(bottom_line) == 0:
            top_line = longer
        else:
            bottom_line = (bottom_line + " " + word).strip()
    return (top_line, bottom_line)

def read_cartridge(path):
    with open(path) as file:
        return json.load(file)

def find_broken_flag_post(cartridge):
    flag_posts = cartridge["flag_posts"]
    counter = 0
    for flag_post in flag_posts:
        counter += 1
        if ("smaller" in flag_post and not step_is_ok(flag_post["smaller"])):
            return counter
        elif ("step" in flag_post and step_is_ok(flag_post["step"])):
            continue
        return counter

def cartridge_problem(path):
    try:
        cartridge = read_cartridge(path)
    except FileNotFoundError:
        return ("No cartridge", "Check the PC")
    except json.JSONDecodeError:
        return("Bad cartridge", "Check the PC")
    if("flag_posts" not in cartridge or len(cartridge["flag_posts"]) == 0):
        return("No flag posts", "Check the PC")
    broken_post = find_broken_flag_post(cartridge)
    if (type(broken_post) == int):
        return ("Fix post " + str(broken_post), "Check the PC")
