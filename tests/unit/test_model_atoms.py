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
