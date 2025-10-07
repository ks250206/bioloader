import pandas as pd

from constant.column import MptColumn

from .base import Operation
from .operation import RowSkipFilter


class FreqNonZeroFilter(Operation):
    """
    Operation to set the frequency to 0 if it is non-zero
    """

    def __init__(self):
        self.row_skip_filter = RowSkipFilter(self._freq_non_zero_predicate)

    def run(self, data: pd.DataFrame) -> pd.DataFrame:
        return self.row_skip_filter.run(data)

    def _freq_non_zero_predicate(self, data: pd.DataFrame) -> pd.Series:
        return data[MptColumn.FREQ_HZ] != 0
