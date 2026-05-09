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
