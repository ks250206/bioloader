from collections.abc import Iterator
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from compiler import ProcessCompiler
from method import MethodType
from method.result import AnalysisResult, ResultBuilder
from mpt_finder import MptFinder
from process import Process
from process_flow import ProcessFlow


class MptProcessFlowRunner:
    """An application service that runs a process flow.

    Args:
        flow: A process flow to run.

    Methods:
        run: Runs the process flow.

    Returns:
        A dictionary of method types and their results.

    Raises:
        RuntimeError: If the process flow fails.
    """

    def __init__(self, flow: ProcessFlow):
        self.__mpts: list[Path] = []
        self.__flow: ProcessFlow = flow
        self.__results: dict[MethodType, AnalysisResult] = {}
        self.__method_types: set[MethodType] = set()

    def run(self, directory: str) -> dict[MethodType, AnalysisResult]:
        """
        Runs the MPT file processing.

        Returns:
            An MPTDataCollection object.
        """

        self.__setup(directory)
        self.__print_start_message()

        process_results = self.__process_mpt_files_in_parallel()
        self.__reduce_results(process_results)

        return self.__results

    def __setup(self, directory: str) -> None:
        self.__find_mpts(directory)
        self.__set_method_types()
        self.__build_results()

    def __find_mpts(self, directory: str) -> None:
        try:
            self.__mpts = MptFinder().run(directory)
        except Exception as e:
            raise RuntimeError(f"Failed to find MPT files in {directory}") from e

    def __set_method_types(self) -> None:
        self.__method_types = self.__flow.get_method_types()

    def __build_results(self) -> None:
        self.__results = ResultBuilder(list(self.__method_types)).build()

    def __print_start_message(self) -> None:
        print("number of mpts: ", len(self.__mpts))
        print(f"methods: {', '.join(str(typ) for typ in self.__method_types)}")
        print("process start")

    def __process_mpt_files_in_parallel(
        self,
    ) -> Iterator[dict[MethodType, AnalysisResult]]:
        with ProcessPoolExecutor() as executor:
            process_results: Iterator[dict[MethodType, AnalysisResult]] = executor.map(
                process_each_mpt_file,
                range(len(self.__mpts)),
                self.__mpts,
                self.__flow.get_processes(),
            )
            return process_results

    def __reduce_results(self, process_results: Iterator[dict[MethodType, AnalysisResult]]) -> None:
        for process_result in process_results:
            for method_type, result in process_result.items():
                for index, data in result.get_result().items():
                    self.__results[method_type].push(index, data)


class MptEachFileProcessor:
    """An processor that processes an MPT file into a MPTDataCollection object.

    Args:
        index: The index of the MPT file.
        filepath: The path to the MPT file.
        processes: The processes to run.

    Methods:
        run: Runs the process.

    Returns:
        A dictionary of method types and their results.
    """

    def __init__(self, index: int, filepath: Path, processes: list[Process]):
        self.__index = index
        self.__filepath = filepath
        self.__processes: list[Process] = processes
        self.__method_types: set[MethodType] = set()
        self.__results: dict[MethodType, AnalysisResult] = {}
        self.__method_types = self.__get_method_types()
        self.__results = self.__get_results()

    def __get_method_types(self) -> set[MethodType]:
        return {process.method_type for process in self.__processes}

    def __get_results(self) -> dict[MethodType, AnalysisResult]:
        return ResultBuilder(self.__method_types).build()

    def run(self) -> dict[MethodType, AnalysisResult]:
        for process in self.__processes:
            exe = ProcessCompiler(process, self.__filepath).compile()
            collection = exe.run(self.__filepath)
            self.__results[process.method_type].push(self.__index, collection)
        return self.__results


def process_each_mpt_file(
    index: int, filepath: Path, processes: list[Process]
) -> dict[MethodType, AnalysisResult]:
    return MptEachFileProcessor(index, filepath, processes).run()
