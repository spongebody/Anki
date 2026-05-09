# anki-tools

Atomic Python wrappers for AnkiConnect actions.

## Requirements

- Python 3.11+
- Anki
- AnkiConnect add-on
- [uv](https://docs.astral.sh/uv/) for dependency management

## Install for Development

```powershell
uv sync --extra dev
```

This creates a `.venv/` and installs runtime + dev dependencies (pytest, ruff).

## Quickstart

```python
from anki_tools.atoms import deck, note, card

print(deck.names())

note_id = note.add({
    "deckName": "Default",
    "modelName": "Basic",
    "fields": {
        "Front": "hello",
        "Back": "world",
    },
    "tags": ["api"],
})

print(card.find("deck:Default hello"))
```

## Batch

```python
from anki_tools.core.client import AnkiConnectClient

client = AnkiConnectClient()

with client.batch() as batch:
    batch.add("deckNames")
    batch.add("findCards", query="deck:Default")
    results = batch.execute()

print(results)
```

## Run Tests

Unit tests (no Anki required):

```powershell
uv run pytest tests/unit -v
```

## Integration Tests

Start Anki with AnkiConnect enabled, then run:

```powershell
$env:ANKI_TOOLS_RUN_INTEGRATION = "1"
uv run pytest tests/integration -v
```

Integration tests are skipped by default.

## Lint

```powershell
uv run ruff check .
```
