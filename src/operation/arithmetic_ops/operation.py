from abc import ABC, abstractmethod
from typing import Literal

import pandas as pd

from constant import MptColumn

type ArithmeticOperationType = Literal["add", "subtract", "multiply", "divide"]


class ArithmeticOperationStrategy(ABC):
    """
    Abstract base class for arithmetic operations
    Caution:
        This Operation has side effect.
        It modifies the input data in place.

    Args:
        column: The column to operate on
        offset_value: The value to offset the column by
        strategy: The strategy to use for the operation
    """

    def __init__(self, column: MptColumn, offset_value: float):
        self._column = column
        self._offset_value = offset_value

    @abstractmethod
    def run(self, data: pd.DataFrame) -> None:
        raise NotImplementedError


class AddOperation(ArithmeticOperationStrategy):
    def run(self, data: pd.DataFrame) -> None:
        data[self._column] = data[self._column] + self._offset_value


class SubtractOperation(ArithmeticOperationStrategy):
    def run(self, data: pd.DataFrame) -> None:
        data[self._column] = data[self._column] - self._offset_value


class MultiplyOperation(ArithmeticOperationStrategy):
    def run(self, data: pd.DataFrame) -> None:
        data[self._column] = data[self._column] * self._offset_value


class DivideOperation(ArithmeticOperationStrategy):
    def __init__(self, column: MptColumn, offset_value: float):
        super().__init__(column, offset_value)
        if offset_value == 0:
            raise ValueError("Offset value cannot be 0")

    def run(self, data: pd.DataFrame) -> None:
        data[self._column] = data[self._column] / self._offset_value


strategy_map: dict[ArithmeticOperationType, type[ArithmeticOperationStrategy]] = {
    "add": AddOperation,
    "subtract": SubtractOperation,
    "multiply": MultiplyOperation,
    "divide": DivideOperation,
}
