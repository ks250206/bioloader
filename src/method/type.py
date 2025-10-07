from enum import StrEnum


class MethodType(StrEnum):
    CCCV = "CCCV"
    PEIS = "PEIS"
    SYMMETRIC_CELL = "SYMMETRIC_CELL"

    def __str__(self) -> str:
        return self.value
