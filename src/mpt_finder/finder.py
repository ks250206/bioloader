import os
from collections.abc import Callable
from pathlib import Path
from typing import Any, Literal

type sorted_key = Literal["file_name", "update_time"]


class MptFinder:
    """
    Finds MPT files in a directory and returns them as a list of Path objects.

    Args:
        directory: The path to the directory to search for MPT files.

    Returns:
        A list of Path objects representing the MPT files found in the directory.

    Raises:
        FileNotFoundError: If the directory does not exist.
        FileNotFoundError: If no MPT files are found in the directory.

    Examples:
        >>> finder = MptFinder()
        >>> finder.run("path/to/directory")
        [<Path "path/to/directory/file1.mpt">, <Path "path/to/directory/file2.mpt">]
    """

    def __init__(self, sorted_by: sorted_key = "file_name") -> None:
        self.__sorted_key = KeyFactory.create(sorted_by)

    def run(self, directory: str) -> list[Path]:
        self.__validate_directory(directory)
        files: list[Path] = self.__mpts_in_directory(directory)
        self.__validate_to_exist_mpt_files(files, directory)
        sorted_files: list[Path] = sorted(files, key=self.__sorted_key)
        return sorted_files

    def __validate_directory(self, directory: str) -> None:
        if not self.__directory_exists(directory):
            raise FileNotFoundError(f"File {directory} not found")

    def __directory_exists(self, directory: str) -> bool:
        return os.path.isdir(directory)

    def __mpts_in_directory(self, directory: str) -> list[Path]:
        return list(Path(directory).glob("*.mpt"))

    def __validate_to_exist_mpt_files(self, files: list[Path], directory: str) -> None:
        if len(files) == 0:
            raise FileNotFoundError(f"No MPT files found in {directory}")


def key_of_file_name(file: Path) -> str:
    return file.name


def key_of_updatetime(file: Path) -> float:
    return file.stat().st_mtime


class KeyFactory:
    """
    Factory class for creating key functions for sorting MPT files.

    Args:
        key: The key to create a function for.

    Returns:
        A callable function that can be used to sort MPT files.

    Examples:
        >>> KeyFactory.create("file_name")
        >>> KeyFactory.create("update_time")


    Raises:
        ValueError: If the key is invalid.
    """

    @staticmethod
    def create(key: sorted_key) -> Callable[[Path], Any]:
        if key == "file_name":
            return key_of_file_name
        elif key == "update_time":
            return key_of_updatetime
        else:
            raise ValueError(f"Invalid key: {key}")
