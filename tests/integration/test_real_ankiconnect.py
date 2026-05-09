import os

import pytest

from anki_tools.atoms import deck, misc

pytestmark = pytest.mark.skipif(
    os.getenv("ANKI_TOOLS_RUN_INTEGRATION") != "1",
    reason="Set ANKI_TOOLS_RUN_INTEGRATION=1 to run real AnkiConnect tests.",
)


def test_real_ankiconnect_version() -> None:
    assert misc.version() >= 6


def test_real_ankiconnect_deck_names() -> None:
    names = deck.names()

    assert isinstance(names, list)
