from brain.cartridge import step_is_ok, split_step, read_cartridge, find_broken_flag_post, cartridge_problem

def test_short_step_is_ok():
    assert step_is_ok("Open the repo") == True


def test_28_letters_is_ok():
    assert step_is_ok("a" * 14 + " " + "b" * 13) == True

def test_29_letters_is_too_long():
    assert step_is_ok("a" * 29) == False

def test_a_step_with_a_pipe_is_refused():
    assert step_is_ok("Open | Repo") == False

def test_empty_step_is_refused():
    assert step_is_ok("") == False

def test_only_spaces_is_refused():
    assert step_is_ok("    ") == False

def test_line_break_is_refused():
    assert step_is_ok("Open the \nrepo") == False

def test_split_keeps_words_in_order():
    assert split_step("Open the settings on it") == ("Open the", "settings on it")

def test_bottom_line_over_14_letters():
    assert step_is_ok("Write a test for level clear") == False

def test_read_cartridge_gets_the_second_step():
    cartridge = read_cartridge("tests/example_cartridge.json")
    assert cartridge["flag_posts"][1]["step"] == "Run the tests"

def test_finds_which_flag_post_is_broken():
    cartridge = {"flag_posts": [{"step": "Open the repo"}, {"step": "Open | repo"}]}
    broken_flag_post = find_broken_flag_post(cartridge)
    assert broken_flag_post == 2

def test_finds_broken_smaller_step():
    cartridge = {"flag_posts": [{"step": "Open the repo"}, {"step": "Open repo", "smaller": "Do | thing"}]}
    broken_smaller = find_broken_flag_post(cartridge)
    assert broken_smaller == 2

def test_good_cartridge_gets_through():
    cartridge = {"flag_posts": [{"step": "Open the repo"}, {"step": "Save the file"}]}
    broken_flag_post = find_broken_flag_post(cartridge)
    assert broken_flag_post is None

def test_missing_cartridge_gives_check_pc_message():
    problem = cartridge_problem("tests/no_such_quest.json")
    assert problem == ("No cartridge", "Check the PC")

def test_broken_cartridge_gives_check_pc_message():
    problem = cartridge_problem("tests/damaged_cartridge.json")
    assert problem == ("Bad cartridge", "Check the PC")

def test_missing_or_damaged_flag_posts_give_error():
    problem = cartridge_problem("tests/no_flag_posts_cartridge.json")
    assert problem == ("No flag posts", "Check the PC")

def test_good_flag_posts_gets_through():
    problem = cartridge_problem("tests/example_cartridge.json")
    assert problem is None

def test_empty_list_of_flag_posts_shows_error():
    problem = cartridge_problem("tests/empty_cartridge.json")
    assert problem == ("No flag posts", "Check the PC")

def test_no_flag_post_step_gives_message_which_one():
    cartridge = {"flag_posts": [{"step": "Open the repo"}, {"stpe": "Run the tests"}]}
    broken_flag_post = find_broken_flag_post(cartridge)
    assert broken_flag_post == 2

def test_cartridge_problem_gives_the_broken_flag_post_number():
    problem = cartridge_problem("tests/broken_post_cartridge.json")
    assert problem == ("Fix post 2", "Check the PC")
