import os
from pathlib import Path
from typing import TextIO

from collection import MptFileMetaData
from constant import MptColumn


class MetaDataParser:
    """Parses the metadata of an MPT file.
    and validate the columns of the header line.

    Args:
        filepath: The path to the MPT file.
        select_columns: The columns to select.
        split_column: The column to split the data by.

    Methods:
        parse: Parses the metadata of an MPT file.
    """

    def __init__(
        self,
        filepath: Path,
        select_columns: list[MptColumn],
        split_column: MptColumn,
    ) -> None:
        self.__filepath: Path = filepath
        self.__select_columns: list[MptColumn] = select_columns
        self.__split_column: MptColumn = split_column
        self.__header_count: int = 0
        self.__metadata_lines: list[str] = []
        self.__header_line: str = ""
        self.__all_columns: list[str] = []

    def parse(self, f: TextIO) -> MptFileMetaData:
        """
        Parses the mpt file and generate a MPTDataCollection object.

        Returns:
            A MPTDataCollection object.
        """
        self.__load_file(f)
        self.__set_all_columns()
        if not self.__contains_all_required_columns():
            raise RuntimeError("Header line does not contain required columns")

        select_columns = [col.value for col in self.__select_columns]
        file_name = self.__get_file_name()
        return MptFileMetaData(
            file_name,
            self.__header_count,
            self.__metadata_lines,
            self.__header_line,
            self.__all_columns,
            select_columns,
            self.__split_column.value,
        )

    def __load_file(self, f: TextIO) -> None:
        """
        Loads the MPT file and extracts metadata, header, and data lines.
        """
        ec_lab_declaration_line = f.readline()
        self.__assert_lab_file(ec_lab_declaration_line)

        nb_header_line = f.readline().strip()
        self.__assert_nb_header_lines(nb_header_line)

        try:
            header_count = int(nb_header_line.split(":", 1)[1].strip())
        except ValueError as e:
            raise RuntimeError("Header count is not a number") from e

        self.__header_count = header_count
        self.__metadata_lines = [f.readline() for _ in range(self.__header_count - 3)]
        self.__header_line = self.__get_header_line_with_no_side_effect(f)

    def __assert_lab_file(self, line: str) -> None:
        if not line.startswith("EC-Lab ASCII FILE"):
            raise RuntimeError("Not an EC-Lab file")

    def __assert_nb_header_lines(self, line: str) -> None:
        if not line.startswith("Nb header lines"):
            raise RuntimeError("Missing header line count")

    def __set_all_columns(self) -> None:
        """
        Sets the all columns of the MPT file.
        Raise RuntimeError if the header line is empty.
        """
        cols = set(self.__header_line.split("\t"))
        if len(cols) == 0:
            raise RuntimeError("Header line is empty")
        self.__all_columns = list(cols)

    def __contains_all_required_columns(self) -> bool:
        """
        Checks if the header line contains the required columns.
        """
        return all(col in self.__all_columns for col in self.__select_columns)

    def __get_header_line_with_no_side_effect(self, f: TextIO) -> str:
        """
        Returns the header line of the MPT file without side effects.
        """
        pos_before = f.tell()
        header_line = f.readline().rstrip("\n")
        f.seek(pos_before)
        return header_line

    def __get_file_name(self) -> str:
        """
        Returns the file name of the MPT file.
        ex) "test.mpt" -> "test.mpt"
        """
        return os.path.basename(self.__filepath)
