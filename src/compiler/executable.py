from pathlib import Path

from collection import MptDataCollection

from .applier import OperationApplier
from .divider import Divider
from .metadata_parser import MetaDataParser
from .selector import SelectReader


class ExecutableProcess:
    """
    An executable process that can be run.

    Args:
        meta_data_parser: A metadata parser.
        selector: A selector.
        divider: A divider.
        ops_applier: An operation applier.

    Methods:
        run: Runs the process.
    """

    def __init__(
        self,
        meta_data_parser: MetaDataParser,
        selector: SelectReader,
        divider: Divider,
        ops_applier: OperationApplier,
    ) -> None:
        self.__meta_data_parser = meta_data_parser
        self.__selector = selector
        self.__divider = divider
        self.__ops_applier = ops_applier

    def run(self, filepath: Path) -> MptDataCollection:
        """
        Runs the process.

        Args:
            filepath: A path to the file to run the process on.

        Returns:
            A MptDataCollection object.
        """

        with open(filepath, encoding="utf-8", errors="replace") as f:
            meta_data = self.__meta_data_parser.parse(f)
            df = self.__selector.run(f)
            df = self.__ops_applier.apply(df)
            dfs = self.__divider.run(df)
        return MptDataCollection(dfs, meta_data)
