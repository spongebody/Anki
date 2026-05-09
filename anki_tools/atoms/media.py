from ..core.client import invoke


def store_file(
    filename: str,
    data: str | None = None,
    path: str | None = None,
    url: str | None = None,
    delete_existing: bool = True,
) -> str:
    """保存媒体文件。对应 action: storeMediaFile"""
    return invoke(
        "storeMediaFile",
        filename=filename,
        data=data,
        path=path,
        url=url,
        deleteExisting=delete_existing,
    )


def retrieve_file(filename: str) -> str | bool:
    """读取媒体文件。对应 action: retrieveMediaFile"""
    return invoke("retrieveMediaFile", filename=filename)


def delete_file(filename: str) -> None:
    """删除媒体文件。对应 action: deleteMediaFile"""
    invoke("deleteMediaFile", filename=filename)


def get_file_names(pattern: str) -> list[str]:
    """按模式获取媒体文件名。对应 action: getMediaFilesNames"""
    return invoke("getMediaFilesNames", pattern=pattern)


def get_dir_path() -> str:
    """获取媒体目录路径。对应 action: getMediaDirPath"""
    return invoke("getMediaDirPath")
