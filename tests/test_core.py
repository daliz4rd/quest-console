from brain.core import next_state


def test_white_on_a_flag_post_clears_the_level():
    assert next_state("flag_post", "white") == "level_clear"

def test_blue_on_a_flag_post_goes_to_camp():
    assert next_state("flag_post", "blue") == "go_to_camp"

def test_white_at_go_to_camp_to_refocus():
    assert next_state("go_to_camp", "white") == "refocus"

def test_blue_at_go_to_camp_ask_big_or_tired():
    assert next_state("go_to_camp", "blue") == "big_or_tired"

def test_white_at_refocus_ask_ready_to_go():
    assert next_state("refocus", "white") == "ready_to_go"

def test_blue_at_refocus_go_resting():
    assert next_state("refocus", "blue") == "resting"

def test_white_at_ready_to_go_back_to_flag_post():
    assert next_state("ready_to_go", "white") == "flag_post"

def test_blue_at_ready_to_go_ask_big_or_tired():
    assert next_state("ready_to_go", "blue") == "big_or_tired"

def test_white_at_big_or_tired_go_flag_post_smaller():
    assert next_state("big_or_tired", "white") == "flag_post_smaller"

def test_blue_at_big_or_tired_go_to_resting():
    assert next_state("big_or_tired", "blue") == "resting"

def test_white_at_resting_to_go_back_to_flag_post():
    assert next_state("resting", "white") == "flag_post"

def test_blue_at_resting_to_end_day():
    assert next_state("resting", "blue") == "end_day"

def test_blue_at_quest_complete_ends_day():
    assert next_state("quest_complete", "blue") == "end_day"

def test_white_at_quest_complete_go_quote_jukebox():
    assert next_state("quest_complete", "white") == "quote_jukebox"

def test_blue_at_level_clear_goes_to_camp():
    assert next_state("level_clear", "blue") == "go_to_camp"

def test_white_at_quote_jukebox_stay_quote_jukebox():
    assert next_state("quote_jukebox", "white") == "quote_jukebox"

def test_blue_at_quote_jukebox_end_day():
    assert next_state("quote_jukebox", "blue") == "end_day"

def test_white_at_end_day_end_day():
    assert next_state("end_day", "white") == "end_day"

def test_white_on_level_clear_and_more_tasks_pending_flag_post_continues():
    assert next_state("level_clear", "white", True) == "flag_post"

def test_white_on_level_clear_all_tasks_done_quest_complete():
    assert next_state("level_clear", "white", False) == "quest_complete"

def test_white_on_flag_post_smaller_back_to_flag_post():
    assert next_state("flag_post_smaller", "white") == "flag_post"

def test_blue_on_flag_post_smaller_go_to_camp():
    assert next_state("flag_post_smaller", "blue") == "go_to_camp"

def test_garbled_button_does_nothing():
    assert next_state("flag_post", "purple") == "flag_post"
