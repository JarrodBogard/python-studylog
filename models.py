from enum import Enum
from typing import Final, TypedDict

MIN_MINUTES: Final = 1
MAX_MINUTES: Final = 1440
MIN_FOCUS: Final = 1
MAX_FOCUS: Final = 5
DEEP_WORK_MINUTES: Final = 60
DEEP_WORK_FOCUS: Final = 4


class MenuChoice(Enum):
    LOG = "1"
    STATS = "2"
    QUIT = "3"


class Session(TypedDict):
    topic: str
    minutes: int
    focus: int
