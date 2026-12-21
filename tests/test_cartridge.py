from brain.cartridge import step_is_ok

def test_short_step_is_ok():
    assert step_is_ok("Open the repo") == True


def test_28_letters_is_ok():
    assert step_is_ok("a" * 28) == True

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
