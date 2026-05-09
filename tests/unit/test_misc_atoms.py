from unittest.mock import Mock

from anki_tools.atoms import misc


def test_version_maps_action(monkeypatch) -> None:
    invoke = Mock(return_value=6)
    monkeypatch.setattr(misc, "invoke", invoke)

    assert misc.version() == 6

    invoke.assert_called_once_with("version")


def test_api_reflect_maps_optional_defaults(monkeypatch) -> None:
    invoke = Mock(return_value={"actions": ["version"]})
    monkeypatch.setattr(misc, "invoke", invoke)

    assert misc.api_reflect() == {"actions": ["version"]}

    invoke.assert_called_once_with("apiReflect", scopes=["actions"], actions=None)
