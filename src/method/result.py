from abc import abstractmethod
from typing import Self

from collection import MptDataCollection

from .type import MethodType


class AnalysisResult:
    def __init__(self) -> None:
        self.__results: dict[int, MptDataCollection] = {}

    def push(self, index: int, data: MptDataCollection) -> Self:
        self.__results[index] = data
        return self

    def publish(self) -> Self:
        return self

    def get_result(self) -> dict[int, MptDataCollection]:
        return self.__results

    @property
    @abstractmethod
    def method_type(self) -> MethodType:
        raise NotImplementedError


class CCCVResults(AnalysisResult):
    def __init__(self) -> None:
        super().__init__()

    def publish(self) -> Self:
        return self

    @property
    def method_type(self) -> MethodType:
        return MethodType.CCCV

    def validate(self, data: MptDataCollection) -> bool:
        return True


class PEISResults(AnalysisResult):
    def __init__(self) -> None:
        super().__init__()

    def publish(self) -> Self:
        return self

    @property
    def method_type(self) -> MethodType:
        return MethodType.PEIS


class SymmetricCellResults(AnalysisResult):
    def __init__(self) -> None:
        super().__init__()

    def publish(self) -> Self:
        return self

    @property
    def method_type(self) -> MethodType:
        return MethodType.SYMMETRIC_CELL


result_from_method: dict[MethodType, type[AnalysisResult]] = {
    MethodType.CCCV: CCCVResults,
    MethodType.PEIS: PEISResults,
    MethodType.SYMMETRIC_CELL: SymmetricCellResults,
}


class ResultBuilder:
    def __init__(self, method_types: list[MethodType] | set[MethodType]):
        self.__method_types = method_types

    def build(self) -> dict[MethodType, AnalysisResult]:
        return {
            method_type: result_from_method[method_type]() for method_type in self.__method_types
        }
