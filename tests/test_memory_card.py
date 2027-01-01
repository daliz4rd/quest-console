from brain.memory_card import flag_posts_cleared, next_flag_post, read_memory_card


def test_memory_card_holds_quest_loaded_and_how_many_cleared():
    memory_card = {"loaded": "lizard-drop", "cleared": {"quest-console": 3, "lizard-drop": 1}}
    cleared = flag_posts_cleared(memory_card)
    assert cleared == 1

def test_quest_shows_flag_post_0_on_first_load():
    memory_card = {"loaded": "new-quest", "cleared": {"quest-console": 3, "lizard-drop": 1}}
    cleared = flag_posts_cleared(memory_card)
    assert cleared == 0

def test_scout_knows_what_next_flag_post_says():
    memory_card = {"loaded": "lizard-drop", "cleared": {"quest-console": 3, "lizard-drop": 1}}
    cartridge = {"flag_posts": [{"step": "Open the repo"}, {"step": "Run the tests"}]}
    assert next_flag_post(cartridge, memory_card) == {"step": "Run the tests"}

def test_finished_quest():
    memory_card = {"loaded": "lizard-drop", "cleared": {"quest-console": 3, "lizard-drop": 2}}
    cartridge = {"flag_posts": [{"step": "Open the repo"}, {"step": "Run the tests"}]}
    assert next_flag_post(cartridge, memory_card) == None

def test_memory_card_reads_correctly():
    memory_card = read_memory_card("tests/example_saves.json")
    assert memory_card["loaded"] == "lizard-drop"
