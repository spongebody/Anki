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
