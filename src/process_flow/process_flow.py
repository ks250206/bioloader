import copy
from collections.abc import Iterable
from itertools import islice

from method import MethodType
from process import Process


class ProcessFlow:
    def __init__(
        self,
        processes: Iterable[list[Process]],
        original_length: int,
    ):
        self.__processes = processes

        self.__original_length = original_length

    def get_method_types(self) -> set[MethodType]:
        methods: set[MethodType] = set()
        processes: Iterable[list[Process]] = copy.deepcopy(self.__processes)
        for process in islice(processes, self.__original_length):
            for p in process:
                methods.add(p.method_type)
        return methods

    def get_processes(self) -> Iterable[list[Process]]:
        return copy.deepcopy(self.__processes)
