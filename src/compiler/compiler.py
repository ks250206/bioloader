from pathlib import Path

from process import Process

from .applier import OperationApplier
from .divider import Divider
from .executable import ExecutableProcess
from .metadata_parser import MetaDataParser
from .selector import SelectReader


class ProcessCompiler:
    def __init__(self, process: Process, filepath: Path) -> None:
        self.__process = process
        self.__filepath = filepath

    def compile(self) -> ExecutableProcess:
        meta_data_parser: MetaDataParser = self.__build_meta_data_parser(self.__filepath)
        selector: SelectReader = self.__build_selector(self.__process)
        divider: Divider = self.__build_divider(self.__process)
        ops_applier: OperationApplier = self.__build_ops_applier(self.__process)

        return ExecutableProcess(meta_data_parser, selector, divider, ops_applier)

    def __build_meta_data_parser(self, filepath: Path) -> MetaDataParser:
        return MetaDataParser(
            filepath, self.__process.get_select_columns(), self.__process.get_divider()
        )

    def __build_selector(self, process: Process) -> SelectReader:
        return SelectReader(process.get_select_columns(), process.get_divider())

    def __build_divider(self, process: Process) -> Divider:
        return Divider(process.get_divider())

    def __build_ops_applier(self, process: Process) -> OperationApplier:
        return OperationApplier(process.get_ops())
