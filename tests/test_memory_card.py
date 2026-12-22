from brain.memory_card import flag_posts_cleared


def test_memory_card_holds_quest_loaded_and_how_many_cleared():
    memory_card = {"loaded": "lizard-drop", "cleared": {"quest-console": 3, "lizard-drop": 1}}
    cleared = flag_posts_cleared(memory_card)
    assert cleared == 1
