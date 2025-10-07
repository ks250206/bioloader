import pandas as pd

from operation import Operation

from .metadata import MptFileMetaData


class MptDataCollection:
    """Manages multiple segments of DataFrame and can output them using a strategy."""

    def __init__(
        self,
        dfs: dict[int, pd.DataFrame],
        metadata: MptFileMetaData,
    ):
        """
        Initializes the MPTDataCollection.

        Args:
            dfs: A dictionary of DataFrames, where the key is the segment index.
        """
        self.__dfs: dict[int, pd.DataFrame] = dfs
        self.__metadata: MptFileMetaData = metadata

    def get_file_name(self) -> str:
        """
        Gets the file name of the collection.
        """
        return self.__metadata.file_name

    def get_select_columns(self) -> list[str]:
        """
        Gets the select columns of the collection.
        """
        return self.__metadata.select_columns

    def get_split_column(self) -> str:
        """
        Gets the split column of the collection.
        """
        return self.__metadata.split_column

    def get_metadata(self) -> MptFileMetaData:
        """
        Gets the metadata of the collection.
        """
        return self.__metadata

    def segment_keys(self) -> list[int]:
        """
        Gets the segment keys.

        Returns:
            A list of segment keys.
        """
        return list(self.__dfs.keys())

    def to_dict(self) -> dict[int, pd.DataFrame]:
        """
        Converts the collection to a dictionary of DataFrames.

        Returns:
            A dictionary of DataFrames.
        """
        return self.__dfs.copy()

    def to_list(self) -> list[pd.DataFrame]:
        """
        Converts the collection to a list of DataFrames.

        Returns:
            A list of DataFrames.
        """
        return [df.copy() for _, df in self.__dfs.items()]

    def concat(self) -> pd.DataFrame:
        """
        Concatenates all DataFrames in the collection into a single DataFrame.

        Returns:
            A concatenated DataFrame.
        """
        frames: list[pd.DataFrame] = []
        for idx, df in self.__dfs.items():
            tmp = df.copy()
            tmp["segment"] = idx
            frames.append(tmp)
        return pd.concat(frames, ignore_index=True)

    def get(self, segment_idx: int) -> pd.DataFrame:
        """
        Gets a DataFrame by its segment index.

        Args:
            segment_idx: The index of the segment.

        Returns:
            A DataFrame.
        """
        return self.__dfs[segment_idx]

    def summary_all(self) -> pd.DataFrame:
        """
        Gets a summary of all DataFrames in the collection.

        Returns:
            A DataFrame containing the summary.
        """
        return self.concat().describe()

    def apply(self, op: Operation) -> "MptDataCollection":
        """
        Applies an operation to the collection.

        Args:
            op: The operation to apply.

        Returns:
            A new MPTDataCollection with the applied data.
        """
        return MptDataCollection(
            {idx: op.run(df) for idx, df in self.__dfs.items()},
            self.__metadata,
        )
