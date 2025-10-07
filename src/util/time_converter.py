import copy
from datetime import timedelta
from typing import Literal

type TimeUnitType = Literal[
    "second", "millisecond", "minute", "hour", "day", "week", "month", "year"
]


class TimeUnit:
    """
    Object to represent a time unit
    """

    def __init__(self, unit: TimeUnitType):
        self.__timedelta = self.__get_timedelta(unit)

    def __truediv__(self, other: "TimeUnit") -> float:
        return self.__timedelta / other.__timedelta

    def get(self) -> timedelta:
        return copy.deepcopy(self.__timedelta)

    def __get_timedelta(self, unit: TimeUnitType) -> timedelta:
        timedelta_map = {
            "second": timedelta(seconds=1),
            "millisecond": timedelta(milliseconds=1),
            "minute": timedelta(minutes=1),
            "hour": timedelta(hours=1),
            "day": timedelta(days=1),
            "week": timedelta(weeks=1),
            "month": timedelta(days=30),
            "year": timedelta(days=365),
        }
        return timedelta_map[unit]


class TimeUnitConverter:
    """
    Utility class to convert time units
    """

    def __init__(self, from_unit: TimeUnit | TimeUnitType, to_unit: TimeUnit | TimeUnitType):
        if isinstance(from_unit, str):
            from_unit = TimeUnit(from_unit)
        if isinstance(to_unit, str):
            to_unit = TimeUnit(to_unit)

        self.__from_unit = from_unit
        self.__to_unit = to_unit

    def get_factor(self) -> float:
        return self.__from_unit / self.__to_unit
