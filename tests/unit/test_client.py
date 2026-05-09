from unittest.mock import Mock

import pytest
import requests

from anki_tools.core.client import AnkiConnectClient
from anki_tools.core.config import AnkiConnectConfig
from anki_tools.core.errors import (
    AnkiConnectActionError,
    AnkiConnectConnectionError,
    AnkiConnectProtocolError,
    AnkiConnectTimeoutError,
)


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
