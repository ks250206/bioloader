from typing import Self

from constant import MptColumn
from method import MethodFactory, MethodType
from operation import Operation

from .process import Process


class ProcessBuilder:
    def __init__(self) -> None:
        self.__select_columns: list[MptColumn] = []
        self.__divide_by: MptColumn = MptColumn.NS
        self.__ops: list[Operation] = []

    def method(self, method: MethodType) -> Self:
        self.__method: MethodType = method
        return self

    def select(self, *args: MptColumn, auto: bool = False) -> Self:
        if auto or not args:
            method = MethodFactory.create(self.__method)
            self.__select_columns = method.get_required_columns()
        else:
            self.__select_columns.extend(args)
        return self

    def divide_by(self, column: MptColumn) -> Self:
        self.__divide_by = column
        return self

    def apply(self, *ops: Operation) -> Self:
        self.__ops.extend(ops)
        return self

    def build(self) -> Process:
        return Process(
            self.__method,
            self.__select_columns,
            self.__divide_by,
            self.__ops,
        )
