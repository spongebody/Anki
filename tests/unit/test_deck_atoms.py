from unittest.mock import Mock

from anki_tools.atoms import deck


def test_names_maps_to_deck_names(monkeypatch) -> None:
    invoke = Mock(return_value=["Default"])
    monkeypatch.setattr(deck, "invoke", invoke)

    assert deck.names() == ["Default"]

    invoke.assert_called_once_with("deckNames")


def test_create_maps_name_to_deck(monkeypatch) -> None:
    invoke = Mock(return_value=123)
    monkeypatch.setattr(deck, "invoke", invoke)

    assert deck.create("Japanese") == 123

    invoke.assert_called_once_with("createDeck", deck="Japanese")


def test_delete_maps_cards_too(monkeypatch) -> None:
    invoke = Mock(return_value=None)
    monkeypatch.setattr(deck, "invoke", invoke)

    assert deck.delete(["Old"], cards_too=False) is None

    invoke.assert_called_once_with("deleteDecks", decks=["Old"], cardsToo=False)


def test_change_maps_cards_and_deck(monkeypatch) -> None:
    invoke = Mock(return_value=None)
    monkeypatch.setattr(deck, "invoke", invoke)

    deck.change([1, 2], "Target")

    invoke.assert_called_once_with("changeDeck", cards=[1, 2], deck="Target")
