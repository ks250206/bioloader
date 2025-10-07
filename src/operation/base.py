from abc import ABC, abstractmethod

import pandas as pd

from .trait import ValidateColumns


class Operation(ABC):
    """
    Abstract base class for operations

    Args:
        data (pd.DataFrame): DataFrame with current
    """

    @abstractmethod
    def run(self, data: pd.DataFrame) -> pd.DataFrame:
        raise NotImplementedError


class ColumnOperation(Operation, ValidateColumns):
    """
    Abstract base class for operations that operate on a specific column
    """

    pass
