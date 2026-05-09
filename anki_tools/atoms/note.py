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
