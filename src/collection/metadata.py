from dataclasses import dataclass


@dataclass(frozen=True)
class MptFileMetaData:
    """Represents the metadata of an MPT file."""

    file_name: str
    header_count: int
    metadata_lines: list[str]
    header_line: str
    all_columns: list[str]
    select_columns: list[str]
    split_column: str
