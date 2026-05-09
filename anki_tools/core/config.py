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
