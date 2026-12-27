from main import ENTRY


def test_entry_is_one_line_within_gate():
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 200
    assert 90 <= len(ENTRY) <= 150


def test_entry_names_song_and_replay_detail():
    assert "One More Time" in ENTRY
    assert "312 plays" in ENTRY
    assert "rewinding" in ENTRY


def test_entry_file_matches():
    with open("entry.txt", encoding="utf-8") as handle:
        assert handle.read().strip() == ENTRY
