import copy

from constant import MptColumn
from method import MethodType
from operation import Operation


class BaseProcess:
    pass


class Process(BaseProcess):
    def __init__(
        self,
        method_type: MethodType,
        select_columns: list[MptColumn],
        divide_by: MptColumn,
        ops: list[Operation],
    ):
        self.__method_type = method_type
        self.__select_columns = select_columns
        self.__divide_by = divide_by
        self.__ops = ops

    @property
    def method_type(self) -> MethodType:
        return self.__method_type

    def get_select_columns(self) -> list[MptColumn]:
        return copy.deepcopy(self.__select_columns)

    def get_divider(self) -> MptColumn:
        return self.__divide_by

    def get_ops(self) -> list[Operation]:
        return copy.deepcopy(self.__ops)


class SkipProcess(BaseProcess): ...
