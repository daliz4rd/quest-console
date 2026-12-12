from brain.core import next_state


def test_white_on_a_quest_clears_the_level():
    assert next_state("quest", "white") == "level_clear"

def test_blue_on_a_quest_goes_to_camp():
    assert next_state("quest", "blue") == "go_to_camp"

def test_white_at_ready_to_go_back_to_quest():
    assert next_state("ready_to_go", "white") == "quest"
