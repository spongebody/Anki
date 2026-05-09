# Anki Tools MVP Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a tested MVP Python package that exposes common AnkiConnect actions as atomic Python functions.

**Architecture:** `core/` owns transport, config, errors, and batch execution. `atoms/` contains thin one-action wrappers grouped by AnkiConnect domain. Tests verify core protocol behavior and atom parameter mapping without requiring Anki, with integration tests gated behind an environment variable.

**Tech Stack:** Python 3.11+, `requests`, `pytest`, optional `ruff`, AnkiConnect v6.

---

## File Structure

- Create: `pyproject.toml` for package metadata, dependencies, and pytest config.
- Create: `README.md` for quickstart and integration-test instructions.
- Create: `anki_tools/__init__.py` for package exports.
- Create: `anki_tools/core/errors.py` for custom exception classes.
- Create: `anki_tools/core/config.py` for client config.
- Create: `anki_tools/core/client.py` for `AnkiConnectClient`, `invoke`, and `Batch`.
- Create: `anki_tools/core/__init__.py` for core exports.
- Create: `anki_tools/atoms/__init__.py` for atom module exports.
- Create: `anki_tools/atoms/deck.py` for deck action wrappers.
- Create: `anki_tools/atoms/note.py` for note action wrappers.
- Create: `anki_tools/atoms/card.py` for card action wrappers.
- Create: `anki_tools/atoms/model.py` for model action wrappers.
- Create: `anki_tools/atoms/media.py` for media action wrappers.
- Create: `anki_tools/atoms/misc.py` for misc action wrappers.
- Create: `anki_tools/composite/__init__.py` as an empty namespace placeholder.
- Create: `tests/unit/test_client.py` for client behavior.
- Create: `tests/unit/test_deck_atoms.py` for deck parameter mapping.
- Create: `tests/unit/test_note_atoms.py` for note parameter mapping.
- Create: `tests/unit/test_card_atoms.py` for card parameter mapping.
- Create: `tests/unit/test_model_atoms.py` for model parameter mapping.
- Create: `tests/unit/test_media_atoms.py` for media parameter mapping.
- Create: `tests/unit/test_misc_atoms.py` for misc parameter mapping.
- Create: `tests/integration/test_real_ankiconnect.py` for real AnkiConnect smoke tests.

## Task 1: Project Skeleton

**Files:**
- Create: `pyproject.toml`
- Create: `README.md`
- Create: `anki_tools/__init__.py`
- Create: `anki_tools/core/__init__.py`
- Create: `anki_tools/atoms/__init__.py`
- Create: `anki_tools/composite/__init__.py`
- Create: `tests/unit/`
- Create: `tests/integration/`

- [ ] **Step 1: Create package and test directories**

Run:

```powershell
New-Item -ItemType Directory -Force -Path anki_tools,anki_tools/core,anki_tools/atoms,anki_tools/composite,tests/unit,tests/integration
```

Expected: directories exist.

- [ ] **Step 2: Create `pyproject.toml`**

Write:

```toml
[build-system]
requires = ["setuptools>=68", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "anki-tools"
version = "0.1.0"
description = "Atomic Python wrappers for AnkiConnect actions."
readme = "README.md"
requires-python = ">=3.11"
dependencies = [
    "requests>=2.31",
]

[project.optional-dependencies]
dev = [
    "pytest>=8.0",
    "ruff>=0.4",
]

[tool.pytest.ini_options]
testpaths = ["tests"]
pythonpath = ["."]

[tool.ruff]
line-length = 100
target-version = "py311"

[tool.ruff.lint]
select = ["E", "F", "I", "UP", "B"]
```

- [ ] **Step 3: Create initial package files**

Write `anki_tools/__init__.py`:

```python
"""Atomic Python wrappers for AnkiConnect."""
```

Write `anki_tools/core/__init__.py`:

```python
"""Core transport, config, and error handling for anki_tools."""
```

Write `anki_tools/atoms/__init__.py`:

```python
"""Atomic AnkiConnect action wrappers."""
```

Write `anki_tools/composite/__init__.py`:

```python
"""Optional workflow helpers built from atom functions."""
```

- [ ] **Step 4: Create README skeleton**

Write `README.md`:

```markdown
# anki-tools

Atomic Python wrappers for AnkiConnect actions.

## Requirements

- Python 3.11+
- Anki
- AnkiConnect add-on

## Quickstart

```python
from anki_tools.atoms import deck

print(deck.names())
```

## Integration Tests

Start Anki with AnkiConnect enabled, then run:

```powershell
$env:ANKI_TOOLS_RUN_INTEGRATION = "1"
pytest tests/integration -v
```
```

- [ ] **Step 5: Verify skeleton**

Run:

```powershell
python -m pytest -q
```

Expected: pytest reports no tests collected or passes once tests exist.

- [ ] **Step 6: Commit**

Run:

```powershell
git add pyproject.toml README.md anki_tools tests
git commit -m "chore: scaffold anki tools package"
```

Expected: commit succeeds. If this directory is not a Git repository, skip commit and note it in the task log.

## Task 2: Core Errors and Config

**Files:**
- Create: `anki_tools/core/errors.py`
- Create: `anki_tools/core/config.py`
- Test: `tests/unit/test_client.py`

- [ ] **Step 1: Write failing tests for config and action error**

Create `tests/unit/test_client.py` with:

```python
from anki_tools.core.config import AnkiConnectConfig
from anki_tools.core.errors import AnkiConnectActionError


def test_config_builds_url() -> None:
    config = AnkiConnectConfig(host="127.0.0.1", port=8765)

    assert config.url == "http://127.0.0.1:8765"


def test_action_error_includes_action_message_and_params() -> None:
    error = AnkiConnectActionError(
        action="addNote",
        message="cannot create note",
        params={"note": {"deckName": "Default"}},
    )

    assert "addNote" in str(error)
    assert "cannot create note" in str(error)
    assert error.action == "addNote"
    assert error.params == {"note": {"deckName": "Default"}}
```

- [ ] **Step 2: Run tests to verify failure**

Run:

```powershell
pytest tests/unit/test_client.py -q
```

Expected: FAIL because `anki_tools.core.config` and `anki_tools.core.errors` are not implemented.

- [ ] **Step 3: Implement errors**

Create `anki_tools/core/errors.py`:

```python
from typing import Any


class AnkiToolsError(Exception):
    """Base exception for anki_tools."""


class AnkiConnectConnectionError(AnkiToolsError):
    """Raised when AnkiConnect cannot be reached."""


class AnkiConnectTimeoutError(AnkiToolsError):
    """Raised when AnkiConnect does not respond before the timeout."""


class AnkiConnectProtocolError(AnkiToolsError):
    """Raised when AnkiConnect returns an invalid protocol response."""


class AnkiConnectActionError(AnkiToolsError):
    """Raised when AnkiConnect returns a non-null error field."""

    def __init__(self, action: str, message: str, params: dict[str, Any] | None = None) -> None:
        self.action = action
        self.message = message
        self.params = params or {}
        super().__init__(f"AnkiConnect action {action!r} failed: {message}")


class AnkiToolsValidationError(AnkiToolsError):
    """Raised when local client configuration or parameters are invalid."""
```

- [ ] **Step 4: Implement config**

Create `anki_tools/core/config.py`:

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class AnkiConnectConfig:
    host: str = "127.0.0.1"
    port: int = 8765
    version: int = 6
    timeout: float = 10
    api_key: str | None = None

    @property
    def url(self) -> str:
        return f"http://{self.host}:{self.port}"
```

- [ ] **Step 5: Run tests**

Run:

```powershell
pytest tests/unit/test_client.py -q
```

Expected: PASS.

- [ ] **Step 6: Commit**

Run:

```powershell
git add anki_tools/core/errors.py anki_tools/core/config.py tests/unit/test_client.py
git commit -m "feat: add core config and errors"
```

Expected: commit succeeds. If this directory is not a Git repository, skip commit and note it in the task log.

## Task 3: Core Client Invoke

**Files:**
- Create: `anki_tools/core/client.py`
- Modify: `anki_tools/core/__init__.py`
- Modify: `tests/unit/test_client.py`

- [ ] **Step 1: Add failing invoke tests**

Append to `tests/unit/test_client.py`:

```python
from unittest.mock import Mock

import pytest
import requests

from anki_tools.core.client import AnkiConnectClient
from anki_tools.core.errors import (
    AnkiConnectConnectionError,
    AnkiConnectProtocolError,
    AnkiConnectTimeoutError,
)


def test_invoke_posts_action_version_params_and_returns_result() -> None:
    session = Mock()
    response = Mock()
    response.json.return_value = {"result": ["Default"], "error": None}
    session.post.return_value = response
    client = AnkiConnectClient(session=session)

    result = client.invoke("deckNames")

    assert result == ["Default"]
    session.post.assert_called_once_with(
        "http://127.0.0.1:8765",
        json={"action": "deckNames", "version": 6, "params": {}},
        timeout=10,
    )


def test_invoke_includes_api_key_when_configured() -> None:
    session = Mock()
    response = Mock()
    response.json.return_value = {"result": 6, "error": None}
    session.post.return_value = response
    client = AnkiConnectClient(api_key="secret", session=session)

    client.invoke("version")

    payload = session.post.call_args.kwargs["json"]
    assert payload["key"] == "secret"


def test_invoke_raises_action_error() -> None:
    session = Mock()
    response = Mock()
    response.json.return_value = {"result": None, "error": "bad action"}
    session.post.return_value = response
    client = AnkiConnectClient(session=session)

    with pytest.raises(AnkiConnectActionError) as exc_info:
        client.invoke("missingAction", value=1)

    assert exc_info.value.action == "missingAction"
    assert exc_info.value.params == {"value": 1}


def test_invoke_raises_timeout_error() -> None:
    session = Mock()
    session.post.side_effect = requests.Timeout("slow")
    client = AnkiConnectClient(session=session)

    with pytest.raises(AnkiConnectTimeoutError):
        client.invoke("deckNames")


def test_invoke_raises_connection_error() -> None:
    session = Mock()
    session.post.side_effect = requests.ConnectionError("offline")
    client = AnkiConnectClient(session=session)

    with pytest.raises(AnkiConnectConnectionError):
        client.invoke("deckNames")


def test_invoke_raises_protocol_error_for_missing_keys() -> None:
    session = Mock()
    response = Mock()
    response.json.return_value = {"unexpected": True}
    session.post.return_value = response
    client = AnkiConnectClient(session=session)

    with pytest.raises(AnkiConnectProtocolError):
        client.invoke("deckNames")
```

- [ ] **Step 2: Run tests to verify failure**

Run:

```powershell
pytest tests/unit/test_client.py -q
```

Expected: FAIL because `AnkiConnectClient` is not implemented.

- [ ] **Step 3: Implement client invoke**

Create `anki_tools/core/client.py`:

```python
from typing import Any

import requests

from .config import AnkiConnectConfig
from .errors import (
    AnkiConnectActionError,
    AnkiConnectConnectionError,
    AnkiConnectProtocolError,
    AnkiConnectTimeoutError,
)


class AnkiConnectClient:
    def __init__(
        self,
        host: str = "127.0.0.1",
        port: int = 8765,
        version: int = 6,
        timeout: float = 10,
        api_key: str | None = None,
        session: requests.Session | None = None,
    ) -> None:
        self.config = AnkiConnectConfig(
            host=host,
            port=port,
            version=version,
            timeout=timeout,
            api_key=api_key,
        )
        self._session = session or requests.Session()

    def invoke(self, action: str, **params: Any) -> Any:
        payload: dict[str, Any] = {
            "action": action,
            "version": self.config.version,
            "params": params,
        }
        if self.config.api_key is not None:
            payload["key"] = self.config.api_key

        try:
            response = self._session.post(
                self.config.url,
                json=payload,
                timeout=self.config.timeout,
            )
        except requests.Timeout as exc:
            raise AnkiConnectTimeoutError(f"AnkiConnect action {action!r} timed out") from exc
        except requests.ConnectionError as exc:
            raise AnkiConnectConnectionError("Could not connect to AnkiConnect") from exc
        except requests.RequestException as exc:
            raise AnkiConnectConnectionError("AnkiConnect request failed") from exc

        try:
            data = response.json()
        except ValueError as exc:
            raise AnkiConnectProtocolError("AnkiConnect returned invalid JSON") from exc

        if not isinstance(data, dict) or "result" not in data or "error" not in data:
            raise AnkiConnectProtocolError("AnkiConnect response must contain result and error")

        if data["error"] is not None:
            raise AnkiConnectActionError(action=action, message=str(data["error"]), params=params)

        return data["result"]

    def request_permission(self) -> Any:
        return self.invoke("requestPermission")

    def check_version(self) -> int:
        return int(self.invoke("version"))


_default_client = AnkiConnectClient()


def invoke(action: str, **params: Any) -> Any:
    return _default_client.invoke(action, **params)
```

- [ ] **Step 4: Export core symbols**

Update `anki_tools/core/__init__.py`:

```python
"""Core transport, config, and error handling for anki_tools."""

from .client import AnkiConnectClient, invoke

__all__ = ["AnkiConnectClient", "invoke"]
```

- [ ] **Step 5: Run tests**

Run:

```powershell
pytest tests/unit/test_client.py -q
```

Expected: PASS.

- [ ] **Step 6: Commit**

Run:

```powershell
git add anki_tools/core/client.py anki_tools/core/__init__.py tests/unit/test_client.py
git commit -m "feat: add AnkiConnect invoke client"
```

Expected: commit succeeds. If this directory is not a Git repository, skip commit and note it in the task log.

## Task 4: Batch Support

**Files:**
- Modify: `anki_tools/core/client.py`
- Modify: `tests/unit/test_client.py`

- [ ] **Step 1: Add failing batch tests**

Append to `tests/unit/test_client.py`:

```python
def test_batch_collects_actions_and_executes_multi() -> None:
    session = Mock()
    response = Mock()
    response.json.return_value = {"result": [1001, 1002], "error": None}
    session.post.return_value = response
    client = AnkiConnectClient(session=session)

    with client.batch() as batch:
        batch.add("addNote", note={"deckName": "Default"})
        batch.add("deckNames")
        result = batch.execute()

    assert result == [1001, 1002]
    payload = session.post.call_args.kwargs["json"]
    assert payload["action"] == "multi"
    assert payload["params"] == {
        "actions": [
            {"action": "addNote", "params": {"note": {"deckName": "Default"}}},
            {"action": "deckNames", "params": {}},
        ]
    }
```

- [ ] **Step 2: Run test to verify failure**

Run:

```powershell
pytest tests/unit/test_client.py::test_batch_collects_actions_and_executes_multi -q
```

Expected: FAIL because `batch()` does not exist.

- [ ] **Step 3: Implement `Batch`**

Update `anki_tools/core/client.py`:

```python
class Batch:
    def __init__(self, client: AnkiConnectClient) -> None:
        self._client = client
        self._actions: list[dict[str, Any]] = []

    def __enter__(self) -> "Batch":
        return self

    def __exit__(self, exc_type: object, exc: object, traceback: object) -> None:
        return None

    def add(self, action: str, **params: Any) -> None:
        self._actions.append({"action": action, "params": params})

    def execute(self) -> Any:
        return self._client.invoke("multi", actions=self._actions)
```

Add this method inside `AnkiConnectClient`:

```python
    def batch(self) -> Batch:
        return Batch(self)
```

Because `Batch` references `AnkiConnectClient`, either place `Batch` after the client class and use a string annotation for `batch()`, or keep `from __future__ import annotations` at the top of the file.

- [ ] **Step 4: Run tests**

Run:

```powershell
pytest tests/unit/test_client.py -q
```

Expected: PASS.

- [ ] **Step 5: Commit**

Run:

```powershell
git add anki_tools/core/client.py tests/unit/test_client.py
git commit -m "feat: add AnkiConnect multi batch helper"
```

Expected: commit succeeds. If this directory is not a Git repository, skip commit and note it in the task log.

## Task 5: Deck Atoms

**Files:**
- Create: `anki_tools/atoms/deck.py`
- Modify: `anki_tools/atoms/__init__.py`
- Test: `tests/unit/test_deck_atoms.py`

- [ ] **Step 1: Write failing deck atom tests**

Create `tests/unit/test_deck_atoms.py`:

```python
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
```

- [ ] **Step 2: Run tests to verify failure**

Run:

```powershell
pytest tests/unit/test_deck_atoms.py -q
```

Expected: FAIL because `anki_tools.atoms.deck` is not implemented.

- [ ] **Step 3: Implement deck atoms**

Create `anki_tools/atoms/deck.py`:

```python
from typing import Any

from ..core.client import invoke


def names() -> list[str]:
    """返回所有 deck 名。对应 action: deckNames"""
    return invoke("deckNames")


def names_and_ids() -> dict[str, int]:
    """返回 deck 名和 id 映射。对应 action: deckNamesAndIds"""
    return invoke("deckNamesAndIds")


def create(name: str) -> int:
    """创建 deck，返回 deck id。对应 action: createDeck"""
    return invoke("createDeck", deck=name)


def delete(names: list[str], cards_too: bool = True) -> None:
    """删除 deck。对应 action: deleteDecks"""
    invoke("deleteDecks", decks=names, cardsToo=cards_too)


def get(card_ids: list[int]) -> dict[str, list[int]]:
    """按 card id 查询所属 deck。对应 action: getDecks"""
    return invoke("getDecks", cards=card_ids)


def change(cards: list[int], deck: str) -> None:
    """移动 cards 到目标 deck。对应 action: changeDeck"""
    invoke("changeDeck", cards=cards, deck=deck)


def get_config(deck: str) -> dict[str, Any]:
    """获取 deck 配置。对应 action: getDeckConfig"""
    return invoke("getDeckConfig", deck=deck)


def save_config(config: dict[str, Any]) -> bool:
    """保存 deck 配置。对应 action: saveDeckConfig"""
    return invoke("saveDeckConfig", config=config)


def set_config_id(decks: list[str], config_id: int) -> bool:
    """设置 deck 配置 id。对应 action: setDeckConfigId"""
    return invoke("setDeckConfigId", decks=decks, configId=config_id)


def clone_config_id(name: str, clone_from: int = 1) -> int | bool:
    """复制 deck 配置。对应 action: cloneDeckConfigId"""
    return invoke("cloneDeckConfigId", name=name, cloneFrom=clone_from)


def remove_config_id(config_id: int) -> bool:
    """删除 deck 配置。对应 action: removeDeckConfigId"""
    return invoke("removeDeckConfigId", configId=config_id)
```

- [ ] **Step 4: Export deck module**

Update `anki_tools/atoms/__init__.py`:

```python
"""Atomic AnkiConnect action wrappers."""

from . import deck

__all__ = ["deck"]
```

- [ ] **Step 5: Run tests**

Run:

```powershell
pytest tests/unit/test_deck_atoms.py -q
```

Expected: PASS.

- [ ] **Step 6: Commit**

Run:

```powershell
git add anki_tools/atoms/deck.py anki_tools/atoms/__init__.py tests/unit/test_deck_atoms.py
git commit -m "feat: add deck atom wrappers"
```

Expected: commit succeeds. If this directory is not a Git repository, skip commit and note it in the task log.

## Task 6: Note Atoms

**Files:**
- Create: `anki_tools/atoms/note.py`
- Modify: `anki_tools/atoms/__init__.py`
- Test: `tests/unit/test_note_atoms.py`

- [ ] **Step 1: Write failing note atom tests**

Create `tests/unit/test_note_atoms.py`:

```python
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
```

- [ ] **Step 2: Run tests to verify failure**

Run:

```powershell
pytest tests/unit/test_note_atoms.py -q
```

Expected: FAIL because `note.py` is not implemented.

- [ ] **Step 3: Implement note atoms**

Create `anki_tools/atoms/note.py`:

```python
from typing import Any

from ..core.client import invoke

NotePayload = dict[str, Any]


def add(note: NotePayload) -> int | None:
    """添加 note。对应 action: addNote"""
    return invoke("addNote", note=note)


def add_many(notes: list[NotePayload]) -> list[int | None]:
    """批量添加 note。对应 action: addNotes"""
    return invoke("addNotes", notes=notes)


def can_add(notes: list[NotePayload]) -> list[bool]:
    """检查 notes 是否可添加。对应 action: canAddNotes"""
    return invoke("canAddNotes", notes=notes)


def find(query: str) -> list[int]:
    """按查询语句查找 notes。对应 action: findNotes"""
    return invoke("findNotes", query=query)


def info(note_ids: list[int]) -> list[dict[str, Any]]:
    """获取 note 信息。对应 action: notesInfo"""
    return invoke("notesInfo", notes=note_ids)


def delete(note_ids: list[int]) -> None:
    """删除 notes。对应 action: deleteNotes"""
    invoke("deleteNotes", notes=note_ids)


def update_fields(note: NotePayload) -> None:
    """更新 note 字段。对应 action: updateNoteFields"""
    invoke("updateNoteFields", note=note)


def add_tags(note_ids: list[int], tags: str) -> None:
    """添加 tags。对应 action: addTags"""
    invoke("addTags", notes=note_ids, tags=tags)


def remove_tags(note_ids: list[int], tags: str) -> None:
    """移除 tags。对应 action: removeTags"""
    invoke("removeTags", notes=note_ids, tags=tags)


def get_tags() -> list[str]:
    """获取所有 tags。对应 action: getTags"""
    return invoke("getTags")


def clear_unused_tags() -> None:
    """清理未使用 tags。对应 action: clearUnusedTags"""
    invoke("clearUnusedTags")
```

- [ ] **Step 4: Export note module**

Update `anki_tools/atoms/__init__.py`:

```python
"""Atomic AnkiConnect action wrappers."""

from . import deck, note

__all__ = ["deck", "note"]
```

- [ ] **Step 5: Run tests**

Run:

```powershell
pytest tests/unit/test_note_atoms.py -q
```

Expected: PASS.

- [ ] **Step 6: Commit**

Run:

```powershell
git add anki_tools/atoms/note.py anki_tools/atoms/__init__.py tests/unit/test_note_atoms.py
git commit -m "feat: add note atom wrappers"
```

Expected: commit succeeds. If this directory is not a Git repository, skip commit and note it in the task log.

## Task 7: Card, Model, Media, and Misc Atoms

**Files:**
- Create: `anki_tools/atoms/card.py`
- Create: `anki_tools/atoms/model.py`
- Create: `anki_tools/atoms/media.py`
- Create: `anki_tools/atoms/misc.py`
- Modify: `anki_tools/atoms/__init__.py`
- Test: `tests/unit/test_card_atoms.py`
- Test: `tests/unit/test_model_atoms.py`
- Test: `tests/unit/test_media_atoms.py`
- Test: `tests/unit/test_misc_atoms.py`

- [ ] **Step 1: Write representative failing tests**

Create `tests/unit/test_card_atoms.py`:

```python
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
```

Create `tests/unit/test_model_atoms.py`:

```python
from unittest.mock import Mock

from anki_tools.atoms import model


def test_field_names_maps_model_name(monkeypatch) -> None:
    invoke = Mock(return_value=["Front", "Back"])
    monkeypatch.setattr(model, "invoke", invoke)

    assert model.field_names("Basic") == ["Front", "Back"]

    invoke.assert_called_once_with("modelFieldNames", modelName="Basic")


def test_find_by_name_maps_model_names(monkeypatch) -> None:
    invoke = Mock(return_value=[{"id": 1}])
    monkeypatch.setattr(model, "invoke", invoke)

    assert model.find_by_name(["Basic"]) == [{"id": 1}]

    invoke.assert_called_once_with("findModelsByName", modelNames=["Basic"])
```

Create `tests/unit/test_media_atoms.py`:

```python
from unittest.mock import Mock

from anki_tools.atoms import media


def test_store_file_maps_delete_existing(monkeypatch) -> None:
    invoke = Mock(return_value="a.png")
    monkeypatch.setattr(media, "invoke", invoke)

    assert media.store_file("a.png", data="base64", delete_existing=False) == "a.png"

    invoke.assert_called_once_with(
        "storeMediaFile",
        filename="a.png",
        data="base64",
        path=None,
        url=None,
        deleteExisting=False,
    )


def test_get_file_names_maps_pattern(monkeypatch) -> None:
    invoke = Mock(return_value=["a.png"])
    monkeypatch.setattr(media, "invoke", invoke)

    assert media.get_file_names("*.png") == ["a.png"]

    invoke.assert_called_once_with("getMediaFilesNames", pattern="*.png")
```

Create `tests/unit/test_misc_atoms.py`:

```python
from unittest.mock import Mock

from anki_tools.atoms import misc


def test_version_maps_action(monkeypatch) -> None:
    invoke = Mock(return_value=6)
    monkeypatch.setattr(misc, "invoke", invoke)

    assert misc.version() == 6

    invoke.assert_called_once_with("version")


def test_api_reflect_maps_optional_defaults(monkeypatch) -> None:
    invoke = Mock(return_value={"actions": ["version"]})
    monkeypatch.setattr(misc, "invoke", invoke)

    assert misc.api_reflect() == {"actions": ["version"]}

    invoke.assert_called_once_with("apiReflect", scopes=["actions"], actions=None)
```

- [ ] **Step 2: Run tests to verify failure**

Run:

```powershell
pytest tests/unit/test_card_atoms.py tests/unit/test_model_atoms.py tests/unit/test_media_atoms.py tests/unit/test_misc_atoms.py -q
```

Expected: FAIL because modules are not implemented.

- [ ] **Step 3: Implement `card.py`**

Create `anki_tools/atoms/card.py`:

```python
from typing import Any

from ..core.client import invoke


def find(query: str) -> list[int]:
    """查找 cards。对应 action: findCards"""
    return invoke("findCards", query=query)


def info(card_ids: list[int]) -> list[dict[str, Any]]:
    """获取 card 信息。对应 action: cardsInfo"""
    return invoke("cardsInfo", cards=card_ids)


def to_notes(card_ids: list[int]) -> list[int]:
    """将 card ids 转为 note ids。对应 action: cardsToNotes"""
    return invoke("cardsToNotes", cards=card_ids)


def suspend(card_ids: list[int]) -> bool:
    """暂停 cards。对应 action: suspend"""
    return invoke("suspend", cards=card_ids)


def unsuspend(card_ids: list[int]) -> bool:
    """取消暂停 cards。对应 action: unsuspend"""
    return invoke("unsuspend", cards=card_ids)


def are_suspended(card_ids: list[int]) -> list[bool]:
    """检查 cards 是否暂停。对应 action: areSuspended"""
    return invoke("areSuspended", cards=card_ids)


def are_due(card_ids: list[int]) -> list[bool]:
    """检查 cards 是否到期。对应 action: areDue"""
    return invoke("areDue", cards=card_ids)


def get_intervals(card_ids: list[int], complete: bool = False) -> list[int] | list[list[int]]:
    """获取 card 间隔。对应 action: getIntervals"""
    return invoke("getIntervals", cards=card_ids, complete=complete)


def mod_time(card_ids: list[int]) -> list[dict[str, int]]:
    """获取 card 修改时间。对应 action: cardsModTime"""
    return invoke("cardsModTime", cards=card_ids)


def set_due_date(card_ids: list[int], days: str) -> bool:
    """设置到期日。对应 action: setDueDate"""
    return invoke("setDueDate", cards=card_ids, days=days)
```

- [ ] **Step 4: Implement `model.py`**

Create `anki_tools/atoms/model.py`:

```python
from typing import Any

from ..core.client import invoke


def names() -> list[str]:
    """返回所有 model 名。对应 action: modelNames"""
    return invoke("modelNames")


def names_and_ids() -> dict[str, int]:
    """返回 model 名和 id 映射。对应 action: modelNamesAndIds"""
    return invoke("modelNamesAndIds")


def field_names(model_name: str) -> list[str]:
    """返回 model 字段名。对应 action: modelFieldNames"""
    return invoke("modelFieldNames", modelName=model_name)


def fields_on_templates(model_name: str) -> dict[str, list[list[str]]]:
    """返回模板上的字段。对应 action: modelFieldsOnTemplates"""
    return invoke("modelFieldsOnTemplates", modelName=model_name)


def create(
    model_name: str,
    in_order_fields: list[str],
    card_templates: list[dict[str, Any]],
    css: str | None = None,
    is_cloze: bool = False,
) -> dict[str, Any]:
    """创建 model。对应 action: createModel"""
    return invoke(
        "createModel",
        modelName=model_name,
        inOrderFields=in_order_fields,
        cardTemplates=card_templates,
        css=css,
        isCloze=is_cloze,
    )


def update_templates(model: dict[str, Any]) -> None:
    """更新 model 模板。对应 action: updateModelTemplates"""
    invoke("updateModelTemplates", model=model)


def update_styling(model: dict[str, Any]) -> None:
    """更新 model 样式。对应 action: updateModelStyling"""
    invoke("updateModelStyling", model=model)


def find_by_name(model_names: list[str]) -> list[dict[str, Any]]:
    """按名称查找 models。对应 action: findModelsByName"""
    return invoke("findModelsByName", modelNames=model_names)
```

- [ ] **Step 5: Implement `media.py`**

Create `anki_tools/atoms/media.py`:

```python
from ..core.client import invoke


def store_file(
    filename: str,
    data: str | None = None,
    path: str | None = None,
    url: str | None = None,
    delete_existing: bool = True,
) -> str:
    """保存媒体文件。对应 action: storeMediaFile"""
    return invoke(
        "storeMediaFile",
        filename=filename,
        data=data,
        path=path,
        url=url,
        deleteExisting=delete_existing,
    )


def retrieve_file(filename: str) -> str | bool:
    """读取媒体文件。对应 action: retrieveMediaFile"""
    return invoke("retrieveMediaFile", filename=filename)


def delete_file(filename: str) -> None:
    """删除媒体文件。对应 action: deleteMediaFile"""
    invoke("deleteMediaFile", filename=filename)


def get_file_names(pattern: str) -> list[str]:
    """按模式获取媒体文件名。对应 action: getMediaFilesNames"""
    return invoke("getMediaFilesNames", pattern=pattern)


def get_dir_path() -> str:
    """获取媒体目录路径。对应 action: getMediaDirPath"""
    return invoke("getMediaDirPath")
```

- [ ] **Step 6: Implement `misc.py`**

Create `anki_tools/atoms/misc.py`:

```python
from typing import Any

from ..core.client import invoke


def version() -> int:
    """获取 AnkiConnect 版本。对应 action: version"""
    return invoke("version")


def request_permission() -> dict[str, Any]:
    """请求 AnkiConnect 权限。对应 action: requestPermission"""
    return invoke("requestPermission")


def multi(actions: list[dict[str, Any]]) -> list[Any]:
    """批量执行 actions。对应 action: multi"""
    return invoke("multi", actions=actions)


def sync() -> None:
    """同步 Anki。对应 action: sync"""
    invoke("sync")


def api_reflect(
    scopes: list[str] | None = None,
    actions: list[str] | None = None,
) -> dict[str, Any]:
    """反射 API 能力。对应 action: apiReflect"""
    return invoke("apiReflect", scopes=scopes or ["actions"], actions=actions)


def get_profiles() -> list[str]:
    """获取 profiles。对应 action: getProfiles"""
    return invoke("getProfiles")


def load_profile(name: str) -> bool:
    """加载 profile。对应 action: loadProfile"""
    return invoke("loadProfile", name=name)
```

- [ ] **Step 7: Export all atom modules**

Update `anki_tools/atoms/__init__.py`:

```python
"""Atomic AnkiConnect action wrappers."""

from . import card, deck, media, misc, model, note

__all__ = ["card", "deck", "media", "misc", "model", "note"]
```

- [ ] **Step 8: Run tests**

Run:

```powershell
pytest tests/unit/test_card_atoms.py tests/unit/test_model_atoms.py tests/unit/test_media_atoms.py tests/unit/test_misc_atoms.py -q
```

Expected: PASS.

- [ ] **Step 9: Commit**

Run:

```powershell
git add anki_tools/atoms tests/unit/test_card_atoms.py tests/unit/test_model_atoms.py tests/unit/test_media_atoms.py tests/unit/test_misc_atoms.py
git commit -m "feat: add card model media and misc atom wrappers"
```

Expected: commit succeeds. If this directory is not a Git repository, skip commit and note it in the task log.

## Task 8: Integration Tests and Documentation

**Files:**
- Create: `tests/integration/test_real_ankiconnect.py`
- Modify: `README.md`

- [ ] **Step 1: Write gated integration tests**

Create `tests/integration/test_real_ankiconnect.py`:

```python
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
```

- [ ] **Step 2: Run integration tests without env var**

Run:

```powershell
pytest tests/integration -q
```

Expected: tests are skipped.

- [ ] **Step 3: Update README with fuller examples**

Update `README.md`:

```markdown
# anki-tools

Atomic Python wrappers for AnkiConnect actions.

## Requirements

- Python 3.11+
- Anki
- AnkiConnect add-on

## Install for Development

```powershell
python -m pip install -e ".[dev]"
```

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

## Integration Tests

Start Anki with AnkiConnect enabled, then run:

```powershell
$env:ANKI_TOOLS_RUN_INTEGRATION = "1"
pytest tests/integration -v
```

Integration tests are skipped by default.
```

- [ ] **Step 4: Run all unit tests**

Run:

```powershell
pytest tests/unit -q
```

Expected: PASS.

- [ ] **Step 5: Run lint if Ruff is installed**

Run:

```powershell
ruff check .
```

Expected: PASS. If Ruff is not installed, run `python -m pip install -e ".[dev]"` and retry.

- [ ] **Step 6: Commit**

Run:

```powershell
git add README.md tests/integration/test_real_ankiconnect.py
git commit -m "docs: add quickstart and integration tests"
```

Expected: commit succeeds. If this directory is not a Git repository, skip commit and note it in the task log.

## Task 9: Final Verification

**Files:**
- Inspect: all files created above.

- [ ] **Step 1: Run full test suite**

Run:

```powershell
pytest -q
```

Expected: all unit tests pass and integration tests are skipped unless `ANKI_TOOLS_RUN_INTEGRATION=1`.

- [ ] **Step 2: Run lint**

Run:

```powershell
ruff check .
```

Expected: PASS.

- [ ] **Step 3: Confirm MVP acceptance criteria**

Check:

```text
- Core client sends AnkiConnect v6 payloads.
- Core client raises typed errors for action, protocol, connection, and timeout failures.
- Batch helper sends a single multi request.
- Deck, note, card, model, media, and misc MVP atoms exist.
- Atom tests verify action names and parameter mapping.
- Integration tests are skipped by default and documented.
- README has quickstart, batch, and integration-test examples.
```

- [ ] **Step 4: Commit final cleanup**

Run:

```powershell
git status --short
git add .
git commit -m "test: verify anki tools mvp"
```

Expected: commit succeeds only if there are final verification edits. If this directory is not a Git repository or there are no changes, skip this step and record why.

## Self-Review

Spec coverage:

- Core client, config, errors, and batch are covered by Tasks 2-4.
- MVP atom modules are covered by Tasks 5-7.
- Testing strategy is covered by Tasks 2-9.
- README and integration-test instructions are covered by Task 8.
- Deferred CLI, async, full GUI/stats, TypedDict expansion, and composite helpers remain outside MVP as specified.

Placeholder scan:

- No task relies on unspecified behavior.
- Each implementation step includes concrete code or command text.
- Commit steps include a skip condition for non-Git directories.

Type consistency:

- Atom signatures use `list[int]`, `dict[str, Any]`, `str`, `bool`, and `None` consistently.
- AnkiConnect camelCase fields are mapped inside atom wrappers.
- `Batch.add()` uses explicit action strings in MVP, matching the spec.
