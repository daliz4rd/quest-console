from brain.core import next_state


def test_white_on_a_quest_clears_the_level():
    assert next_state("quest", "white") == "level_clear"
