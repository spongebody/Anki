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
