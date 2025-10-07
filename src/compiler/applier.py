import pandas as pd

from operation import Operation


class OperationApplier:
    """
    Applies a list of operations to a dataframe.
    """

    def __init__(self, operations: list[Operation]):
        self.__operations = operations

    def apply(self, df: pd.DataFrame) -> pd.DataFrame:
        df_applied = df
        for op in self.__operations:
            df_applied = op.run(df_applied)
        return df_applied
