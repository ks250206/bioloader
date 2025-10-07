from collections.abc import Callable, Iterable

import pandas as pd

from constant import MptColumn
from util.time_converter import TimeUnitConverter, TimeUnitType

from .arithmetic_ops import ArithmeticOperationType, strategy_map
from .base import ColumnOperation, Operation


class ColumnOffsetOperation(ColumnOperation):
    """
    Operation to offset a specific column by a constant value

    type: The type of operation to perform
        add: Add the offset value to the column
        subtract: Subtract the offset value from the column
        multiply: Multiply the column by the offset value
        divide: Divide the column by the offset value
    """

    def __init__(
        self,
        column: MptColumn,
        offset_value: float,
        type: ArithmeticOperationType,
    ):
        """
        Initialize the ColumnOffsetOperation

        Args:
            column: The column to operate on
            offset_value: The value to offset the column by
            strategy: The strategy to use for the operation
        Raises:
            ValueError: If the type is invalid
        """
        if type not in strategy_map:
            raise ValueError(f"Invalid type: {type}")

        self.__column = column
        self.__offset_value = offset_value

        self.__strategy = strategy_map[type]

    def run(self, data: pd.DataFrame) -> pd.DataFrame:
        """
        Run the operation

        Args:
            data (pd.DataFrame): DataFrame with the column to operate on

        Returns:
            pd.DataFrame: DataFrame with the column offset by the offset value

        Raises:
            ValueError: If the column is not found in the data
        """
        self.validate_columns_exist(data, self.__column)

        out = data.copy()
        self.__strategy(self.__column, self.__offset_value).run(out)

        return out


class CurrentDividedByAreaCm2(Operation):
    """
    Operation to divide current by area in cm2

    Args:
        area_cm2 (float): Area in cm2

    Returns:
        pd.DataFrame: DataFrame with current divided by area in cm2
    """

    def __init__(self, area_cm2: float):
        self.__ops = ColumnOffsetOperation(MptColumn.I_MA, area_cm2, "divide")

    def run(self, data: pd.DataFrame) -> pd.DataFrame:
        """
        Run the operation

        Args:
            data (pd.DataFrame): DataFrame with current

        Returns:
            pd.DataFrame: DataFrame with current divided by area in cm2

        Raises:
            ValueError: If area is 0 or negative
        """
        return self.__ops.run(data)


class TimeShiftOperation(Operation):
    """
    Operation to shift the time by a constant value
    """

    def __init__(self, shift_seconds: float) -> None:
        self.__ops = ColumnOffsetOperation(MptColumn.TIME_S, shift_seconds, "add")

    def run(self, data: pd.DataFrame) -> pd.DataFrame:
        return self.__ops.run(data)


class TimeUnitConverterOperation(Operation):
    """
    Operation to convert the time unit

    Args:
        from_unit: The unit to convert from
        to_unit: The unit to convert to

    Returns:
        pd.DataFrame: DataFrame with the time unit converted

    Raises:
        ValueError: If the from_unit or to_unit is invalid
        ValueError: If Time_S column is not found in the data
    """

    def __init__(self, from_unit: TimeUnitType, to_unit: TimeUnitType) -> None:
        self.__converter = TimeUnitConverter(from_unit, to_unit)
        factor = self.__converter.get_factor()
        self.__ops = ColumnOffsetOperation(MptColumn.TIME_S, factor, "multiply")

    def run(self, data: pd.DataFrame) -> pd.DataFrame:
        return self.__ops.run(data)


class CapacityDividedByCathodeWeightMg(Operation):
    """
    Operation to divide capacity by cathode weight in mg

    Args:
        weight_mg (float): Cathode weight in mg

    Returns:
        pd.DataFrame: DataFrame with capacity divided by cathode weight in mg

    Raises:
        ValueError: If weight is 0 or negative
    """

    def __init__(self, weight_mg: float):
        self.__ops = ColumnOffsetOperation(MptColumn.CAPACITY_MA_H, weight_mg, "divide")

    def run(self, data: pd.DataFrame) -> pd.DataFrame:
        return self.__ops.run(data)


class EweShiftOperation(Operation):
    """
    Operation to shift the EWE voltage by a constant value
    """

    def __init__(self, shift_value: float):
        self.__ops = ColumnOffsetOperation(MptColumn.EWE_V, shift_value, "add")

    def run(self, data: pd.DataFrame) -> pd.DataFrame:
        return self.__ops.run(data)


class RowSkipFilter(Operation):
    """A filter that skips rows based on a predicate."""

    def __init__(self, predicate: Callable[[pd.DataFrame], pd.Series]):
        """
        Initializes the filter with a predicate function.

        Args:
            predicate: A function that takes a DataFrame and
            returns a boolean Series indicating which rows to keep.
        """
        self.predicate: Callable[[pd.DataFrame], pd.Series] = predicate

    def run(self, data: pd.DataFrame) -> pd.DataFrame:
        """
        Filters the DataFrame based on the predicate.

        Args:
            df: The DataFrame to filter.

        Returns:
            A DataFrame with rows that satisfy the predicate.
        """
        out = data.copy()
        out = out[self.predicate(out)]
        return out


class OperationSuite(Operation):
    """A filter that applies a sequence of filters."""

    def __init__(self, ops: Iterable[Operation]):
        """
        Initializes the filter suite with a collection of filters.

        Args:
            filters: An iterable of Filter objects.
        """
        self.__ops = ops

    def run(self, data: pd.DataFrame) -> pd.DataFrame:
        """
        Applies each filter in the suite to the DataFrame in sequence.

        Args:
            data: The DataFrame to filter.

        Returns:
            The filtered DataFrame after applying all filters.
        """
        data_applied = data
        for op in self.__ops:
            data_applied = op.run(data_applied)
        return data_applied
