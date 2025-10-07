from collections.abc import Iterator
from itertools import chain, cycle, repeat
from typing import Self

from process import Process

from .process_flow import ProcessFlow


class ProcessFlowBuilder:
    """A builder for creating a process flow.

    Methods:
        method: Add methods to the process flow.
        push: Add a process or list of processes to the process flow.
        is_cyclic(default: False): Set whether the process flow is cyclic.
        build: Build the process flow.
    """

    def __init__(self) -> None:
        """Initialize the builder."""

        self.__processes: list[list[Process]] = []
        self.__is_cyclic: bool = False

    def push(self, processes: Process | list[Process]) -> Self:
        """Add a process or list of processes to the process flow."""
        if not processes:
            raise ValueError("No processes to add.")
        if isinstance(processes, Process):
            processes = [processes]

        self.__processes.append(processes)
        return self

    def is_cyclic(self, boolean: bool) -> Self:
        """Set whether the process flow is cyclic.

        If True, the process flow will be cyclic.
            ex) A, B, C, A, B, C, ...

        If False, the last process will be repeated.
            ex) A, B, C, C, C, C, ...

        Args:
            boolean: A boolean indicating whether the process flow is cyclic.
        """
        self.__is_cyclic = boolean
        return self

    def build(self) -> ProcessFlow:
        """Build the process flow."""

        if not self.__processes:
            raise ValueError("No processes to build.")
        original_length = len(self.__processes)
        if self.__is_cyclic:
            processes: Iterator[list[Process]] = cycle(self.__processes)
        else:
            processes = chain(self.__processes, repeat(self.__processes[-1]))

        return ProcessFlow(
            processes,
            original_length,
        )
