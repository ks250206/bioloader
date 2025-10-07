from typing import TextIO

import pandas as pd

from constant import MptColumn


class SelectReader:
    """
    Selects columns from a MPT file.
    and outputs a pandas DataFrame with the selected columns.

    Args:
        select_columns: The columns to select.
        split_column: The column to split the data by.

    """

    def __init__(self, select_columns: list[MptColumn], split_column: MptColumn):
        """
        Initializes the SelectReader.
        """
        self.__select_columns = select_columns
        self.__split_column = split_column

    def run(self, f: TextIO) -> pd.DataFrame:
        """
        Reads the data with the select_columns and split_column from the MPT file.

        Args:
            f: The MPT file to read.

        Returns:
            A pandas DataFrame with the selected columns.
        """
        usecols = [col.value for col in [*self.__select_columns, self.__split_column]]
        df = pd.read_csv(  # type: ignore[unused-ignore]
            f,
            sep="\t",
            usecols=usecols,
        )
        return df
