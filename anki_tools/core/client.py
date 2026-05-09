from __future__ import annotations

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

    def batch(self) -> Batch:
        return Batch(self)


class Batch:
    def __init__(self, client: AnkiConnectClient) -> None:
        self._client = client
        self._actions: list[dict[str, Any]] = []

    def __enter__(self) -> Batch:
        return self

    def __exit__(self, exc_type: object, exc: object, traceback: object) -> None:
        return None

    def add(self, action: str, **params: Any) -> None:
        self._actions.append({"action": action, "params": params})

    def execute(self) -> Any:
        return self._client.invoke("multi", actions=self._actions)


_default_client = AnkiConnectClient()


def invoke(action: str, **params: Any) -> Any:
    return _default_client.invoke(action, **params)
