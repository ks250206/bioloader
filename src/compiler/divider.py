import pandas as pd

from constant import MptColumn


class Divider:
    """
    Divides the dataframe into dictionary of dataframes with the cycle number as the key.
    """

    def __init__(self, split_column: MptColumn):
        """
        Initializes the Divider.
        """
        self._split_column = split_column

    def run(self, df: pd.DataFrame) -> dict[int, pd.DataFrame]:
        """
        Splits the data into segments based on the split_column.
        """
        df = self.__add_cycle_column(df)
        return self.__group_by_cycle(df)

    def __add_cycle_column(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Adds a cycle column to the dataframe.
        The cycle column is the number of the cycle.
        """
        df = self.__add_ns_changed_column(df)
        df["_cycle"] = df["_ns_changed"].cumsum()
        return df

    def __add_ns_changed_column(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Adds a ns_changed column to the dataframe.
        The ns_changed column is 1 if the split_column changes, 0 otherwise.
        """
        ischanged = df[df[self._split_column].diff().fillna(0) != 0].index  # type: ignore[unused-ignore]
        df["_ns_changed"] = 0
        df.loc[ischanged, "_ns_changed"] = 1
        return df

    def __group_by_cycle(self, df: pd.DataFrame) -> dict[int, pd.DataFrame]:
        """
        Groups the dataframe by the cycle column.
        """
        return {
            int(key): group.drop(columns=["_ns_changed", "_cycle"], axis=1)  # type: ignore[unused-ignore]
            for key, group in df.groupby("_cycle")  # type: ignore[unused-ignore]
            if isinstance(key, int)
        }
