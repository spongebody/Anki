# Anki Tools Design Spec

## 1. Background

This project builds a Python atomic tool library for Anki operations through AnkiConnect.
The first priority is a clean and reliable foundation, not a broad automation framework.

The library exposes AnkiConnect actions as small Python functions. Each atom function is a
thin wrapper around exactly one AnkiConnect action. Business workflows live outside the atom
layer, either in `composite/` or in user scripts.

## 2. Goals

- Provide a Python package named `anki_tools`.
- Use AnkiConnect as the only transport for Anki operations.
- Keep `core/`, `atoms/`, and optional `composite/` responsibilities separate.
- Wrap AnkiConnect actions with Pythonic snake_case functions.
- Centralize HTTP transport, timeout handling, API key support, response parsing, and errors.
- Make parameter mapping testable without a running Anki instance.
- Include a small integration-test path for real AnkiConnect verification.

## 3. Non-Goals for MVP

- No CLI in the first milestone.
- No async client in the first milestone.
- No full `gui.py` or `stats.py` coverage in the first milestone.
- No business behavior in atom functions.
- No automatic code generation in the first milestone.
- No pydantic dependency in the first milestone.

## 4. Architecture

The package has three conceptual layers:

```text
anki_tools/
├── core/       # transport, config, errors, batch
├── atoms/      # one Python function = one AnkiConnect action
└── composite/  # optional user-oriented combinations, not part of the atom contract
```

`core/` is the only layer allowed to talk to AnkiConnect over HTTP.

`atoms/` imports `invoke` from `core.client` and never calls `requests` directly.

`composite/` may combine atoms, perform existence checks, apply defaults, retry workflows, or
provide higher-level helpers. `atoms/` must never depend on `composite/`.

## 5. Package Structure for MVP

```text
anki_tools/
├── __init__.py
├── core/
│   ├── __init__.py
│   ├── client.py
│   ├── config.py
│   └── errors.py
├── atoms/
│   ├── __init__.py
│   ├── deck.py
│   ├── card.py
│   ├── note.py
│   ├── model.py
│   ├── media.py
│   └── misc.py
└── composite/
    └── __init__.py
```

Tests:

```text
tests/
├── unit/
│   ├── test_client.py
│   ├── test_deck_atoms.py
│   ├── test_note_atoms.py
│   ├── test_card_atoms.py
│   ├── test_model_atoms.py
│   ├── test_media_atoms.py
│   └── test_misc_atoms.py
└── integration/
    └── test_real_ankiconnect.py
```

## 6. Core Contract

`anki_tools.core.client` provides:

```python
class AnkiConnectClient:
    def __init__(
        self,
        host: str = "127.0.0.1",
        port: int = 8765,
        version: int = 6,
        timeout: float = 10,
        api_key: str | None = None,
    ) -> None:
        ...

    def invoke(self, action: str, **params: object) -> object:
        ...

    def request_permission(self) -> object:
        ...

    def check_version(self) -> int:
        ...

    def batch(self) -> "Batch":
        ...
```

Module-level helpers:

```python
_default_client = AnkiConnectClient()

def invoke(action: str, **params: object) -> object:
    return _default_client.invoke(action, **params)
```

The request payload is:

```json
{
  "action": "deckNames",
  "version": 6,
  "params": {}
}
```

When `api_key` is configured, the payload also includes:

```json
{
  "key": "configured-api-key"
}
```

The response contract is:

- If `error` is `null`, return `result`.
- If `error` is not `null`, raise `AnkiConnectActionError`.
- If the HTTP connection fails, raise `AnkiConnectConnectionError`.
- If the HTTP request times out, raise `AnkiConnectTimeoutError`.
- If the response cannot be parsed as valid AnkiConnect JSON, raise `AnkiConnectProtocolError`.
- If local client parameters are invalid, raise `AnkiToolsValidationError`.

## 7. Error Types

`anki_tools.core.errors` defines:

```text
AnkiToolsError
├── AnkiConnectConnectionError
├── AnkiConnectTimeoutError
├── AnkiConnectProtocolError
├── AnkiConnectActionError
└── AnkiToolsValidationError
```

`AnkiConnectActionError` stores at least:

- `action`
- `message`
- `params`

Connection and timeout errors should preserve the original exception as `__cause__`.

## 8. Atom Function Rules

Every atom follows these rules:

- One function maps to one AnkiConnect action.
- Function and parameter names use snake_case.
- AnkiConnect field names are mapped inside the wrapper.
- Every parameter and return value has a type annotation.
- Every docstring includes `对应 action: <actionName>`.
- Atom functions do not check existence, cache, retry workflows, or combine actions.
- Atom functions do not swallow `AnkiConnectActionError`.

Example:

```python
from typing import Any

from ..core.client import invoke


def names() -> list[str]:
    """返回所有 deck 名。对应 action: deckNames"""
    return invoke("deckNames")  # type: ignore[return-value]


def create(name: str) -> int:
    """创建 deck，返回 deck id。对应 action: createDeck"""
    return invoke("createDeck", deck=name)  # type: ignore[return-value]


def delete(names: list[str], cards_too: bool = True) -> None:
    """删除 deck。对应 action: deleteDecks"""
    invoke("deleteDecks", decks=names, cardsToo=cards_too)
```

## 9. MVP Action Coverage

MVP covers enough actions to support a real create/find/update workflow.

`misc.py`:

- `version` -> `version()`
- `requestPermission` -> `request_permission()`
- `multi` -> `multi(actions)`
- `sync` -> `sync()`
- `apiReflect` -> `api_reflect(scopes=None, actions=None)`
- `getProfiles` -> `get_profiles()`
- `loadProfile` -> `load_profile(name)`

`deck.py`:

- `deckNames` -> `names()`
- `deckNamesAndIds` -> `names_and_ids()`
- `createDeck` -> `create(name)`
- `deleteDecks` -> `delete(names, cards_too=True)`
- `getDecks` -> `get(card_ids)`
- `changeDeck` -> `change(cards, deck)`
- `getDeckConfig` -> `get_config(deck)`
- `saveDeckConfig` -> `save_config(config)`
- `setDeckConfigId` -> `set_config_id(decks, config_id)`
- `cloneDeckConfigId` -> `clone_config_id(name, clone_from=1)`
- `removeDeckConfigId` -> `remove_config_id(config_id)`

`note.py`:

- `addNote` -> `add(note)`
- `addNotes` -> `add_many(notes)`
- `canAddNotes` -> `can_add(notes)`
- `findNotes` -> `find(query)`
- `notesInfo` -> `info(note_ids)`
- `deleteNotes` -> `delete(note_ids)`
- `updateNoteFields` -> `update_fields(note)`
- `addTags` -> `add_tags(note_ids, tags)`
- `removeTags` -> `remove_tags(note_ids, tags)`
- `getTags` -> `get_tags()`
- `clearUnusedTags` -> `clear_unused_tags()`

`card.py`:

- `findCards` -> `find(query)`
- `cardsInfo` -> `info(card_ids)`
- `cardsToNotes` -> `to_notes(card_ids)`
- `suspend` -> `suspend(card_ids)`
- `unsuspend` -> `unsuspend(card_ids)`
- `areSuspended` -> `are_suspended(card_ids)`
- `areDue` -> `are_due(card_ids)`
- `getIntervals` -> `get_intervals(card_ids, complete=False)`
- `cardsModTime` -> `mod_time(card_ids)`
- `setDueDate` -> `set_due_date(card_ids, days)`

`model.py`:

- `modelNames` -> `names()`
- `modelNamesAndIds` -> `names_and_ids()`
- `modelFieldNames` -> `field_names(model_name)`
- `modelFieldsOnTemplates` -> `fields_on_templates(model_name)`
- `createModel` -> `create(model_name, in_order_fields, card_templates, css=None, is_cloze=False)`
- `updateModelTemplates` -> `update_templates(model)`
- `updateModelStyling` -> `update_styling(model)`
- `findModelsByName` -> `find_by_name(model_names)`

`media.py`:

- `storeMediaFile` -> `store_file(filename, data=None, path=None, url=None, delete_existing=True)`
- `retrieveMediaFile` -> `retrieve_file(filename)`
- `deleteMediaFile` -> `delete_file(filename)`
- `getMediaFilesNames` -> `get_file_names(pattern)`
- `getMediaDirPath` -> `get_dir_path()`

## 10. Batch Contract

MVP batch supports explicit action strings:

```python
with client.batch() as batch:
    batch.add("addNote", note=note_1)
    batch.add("addNote", note=note_2)

results = batch.execute()
```

This sends one AnkiConnect `multi` request:

```json
{
  "action": "multi",
  "version": 6,
  "params": {
    "actions": [
      {"action": "addNote", "params": {"note": "..."}},
      {"action": "addNote", "params": {"note": "..."}}
    ]
  }
}
```

Supporting atom functions directly inside `batch.add()` is deferred to a later milestone.

## 11. Testing Strategy

Unit tests:

- Mock HTTP calls for `AnkiConnectClient.invoke()`.
- Verify request payloads, including version and API key.
- Verify timeout, connection, action, and protocol errors.
- Monkeypatch atom modules' `invoke` function.
- Verify every atom maps Python parameters to AnkiConnect params correctly.

Integration tests:

- Skipped by default.
- Enabled with `ANKI_TOOLS_RUN_INTEGRATION=1`.
- Require Anki with AnkiConnect running on `127.0.0.1:8765`.
- Verify `version()`, `deck.names()`, and a minimal note add/find flow.

## 12. MVP Acceptance Criteria

- `pytest` passes.
- `ruff check .` passes if Ruff is included in project tooling.
- `deck.names()` returns the real deck list when AnkiConnect is running.
- `note.add()` can add a Basic note.
- `card.find()` can find cards with an Anki search query.
- `client.batch()` can add multiple notes through one `multi` call.
- README includes install, quickstart, and integration-test instructions.

## 13. Iteration Roadmap

### 0.2 Action Coverage

- Add `gui.py` and `stats.py`.
- Expand toward full AnkiConnect v6 coverage.
- Add `docs/action-coverage.md`.
- Use `apiReflect` to compare local wrappers against runtime-supported actions.

### 0.3 Type Improvements

- Add `TypedDict` definitions for notes, cards, models, templates, and media inputs.
- Replace broad `dict[str, Any]` types where the AnkiConnect shape is stable.
- Keep runtime dependencies minimal.

### 0.4 Batch Improvements

- Support `batch.add(note.add, note_data)`.
- Introduce a clean request-builder mechanism for atom functions.
- Avoid introspecting Python function bodies.

### 0.5 Configuration and Multi-Client

- Add environment-variable config:
  - `ANKI_CONNECT_HOST`
  - `ANKI_CONNECT_PORT`
  - `ANKI_CONNECT_VERSION`
  - `ANKI_CONNECT_TIMEOUT`
  - `ANKI_CONNECT_API_KEY`
- Add `set_default_client()`, `get_default_client()`, and `use_client(client)`.
- Consider `~/.config/anki_tools/config.toml`.

### 0.6 CLI and Composite

- Add a Typer-based CLI only when Python API usage has stabilized.
- Add small composite helpers such as `ensure_deck()` and `add_basic_note()`.
- Document that composite helpers are workflow utilities, not atom wrappers.

## 14. Design Boundary

The library should remain a Pythonic mirror of AnkiConnect at the atom layer.
The atom layer is not responsible for business workflows, user preferences, or learning-card
generation logic. That boundary is what keeps later automation reliable.
