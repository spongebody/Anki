from unittest.mock import Mock

from anki_tools.atoms import card


def test_find_maps_query(monkeypatch) -> None:
    invoke = Mock(return_value=[10])
    monkeypatch.setattr(card, "invoke", invoke)

    assert card.find("deck:Default") == [10]

    invoke.assert_called_once_with("findCards", query="deck:Default")


def test_get_intervals_maps_complete(monkeypatch) -> None:
    invoke = Mock(return_value=[1, 2])
    monkeypatch.setattr(card, "invoke", invoke)

    assert card.get_intervals([10, 11], complete=True) == [1, 2]

    invoke.assert_called_once_with("getIntervals", cards=[10, 11], complete=True)
