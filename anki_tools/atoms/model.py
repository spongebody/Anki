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
