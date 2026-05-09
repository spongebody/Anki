from unittest.mock import Mock

from anki_tools.atoms import media


def test_store_file_maps_delete_existing(monkeypatch) -> None:
    invoke = Mock(return_value="a.png")
    monkeypatch.setattr(media, "invoke", invoke)

    assert media.store_file("a.png", data="base64", delete_existing=False) == "a.png"

    invoke.assert_called_once_with(
        "storeMediaFile",
        filename="a.png",
        data="base64",
        path=None,
        url=None,
        deleteExisting=False,
    )


def test_get_file_names_maps_pattern(monkeypatch) -> None:
    invoke = Mock(return_value=["a.png"])
    monkeypatch.setattr(media, "invoke", invoke)

    assert media.get_file_names("*.png") == ["a.png"]

    invoke.assert_called_once_with("getMediaFilesNames", pattern="*.png")
