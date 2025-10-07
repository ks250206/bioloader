import pandas as pd

from constant import MptColumn


class ValidateColumns:
    """
    Trait for operations that validate columns exist
    """

    def validate_columns_exist(self, data: pd.DataFrame, *columns: MptColumn) -> None:
        if not all(arg in data.columns for arg in columns):
            raise ValueError(f"Columns {columns} not found in data")
