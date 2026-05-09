from unittest.mock import Mock

from anki_tools.atoms import note


def test_add_maps_note(monkeypatch) -> None:
    invoke = Mock(return_value=1001)
    monkeypatch.setattr(note, "invoke", invoke)
    note_data = {"deckName": "Default", "modelName": "Basic", "fields": {"Front": "A", "Back": "B"}}

    assert note.add(note_data) == 1001

    invoke.assert_called_once_with("addNote", note=note_data)


def test_find_maps_query(monkeypatch) -> None:
    invoke = Mock(return_value=[1, 2])
    monkeypatch.setattr(note, "invoke", invoke)

    assert note.find("deck:Default") == [1, 2]

    invoke.assert_called_once_with("findNotes", query="deck:Default")


def test_add_tags_maps_notes_and_tags(monkeypatch) -> None:
    invoke = Mock(return_value=None)
    monkeypatch.setattr(note, "invoke", invoke)

    note.add_tags([1, 2], "api generated")

    invoke.assert_called_once_with("addTags", notes=[1, 2], tags="api generated")
