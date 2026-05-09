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
