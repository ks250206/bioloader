import copy
from abc import ABC, abstractmethod

from constant import MptColumn

from .result import AnalysisResult, CCCVResults, PEISResults, SymmetricCellResults
from .type import MethodType


class Method(ABC):
    """
    Abstract base class for methods.
    """

    def __init__(self):
        self._required_columns: list[MptColumn] = []

    def get_required_columns(self) -> list[MptColumn]:
        return copy.deepcopy(self._required_columns)

    @abstractmethod
    def publish(self) -> AnalysisResult:
        raise NotImplementedError


class CCCVMethod(Method):
    def __init__(self):
        self._required_columns = [
            MptColumn.EWE_V,
            MptColumn.CAPACITY_MA_H,
            MptColumn.I_MA,
            MptColumn.TIME_S,
        ]

    def publish(self) -> AnalysisResult:
        return CCCVResults()


class PEISMethod(Method):
    def __init__(self):
        self._required_columns = [
            MptColumn.FREQ_HZ,
            MptColumn.RE_Z_OHM,
            MptColumn.IM_Z_OHM,
        ]

    def publish(self) -> AnalysisResult:
        return PEISResults()


class SymmetricCellMethod(Method):
    def __init__(self):
        self._required_columns = [
            MptColumn.EWE_V,
            MptColumn.I_MA,
            MptColumn.TIME_S,
        ]

    def publish(self) -> AnalysisResult:
        return SymmetricCellResults()


class MethodFactory:
    @staticmethod
    def create(method_type: MethodType):
        match method_type:
            case MethodType.CCCV:
                return CCCVMethod()
            case MethodType.PEIS:
                return PEISMethod()
            case MethodType.SYMMETRIC_CELL:
                return SymmetricCellMethod()
            case _:  # type: ignore[unused-ignore]
                raise ValueError(f"Invalid method type: {method_type}")
