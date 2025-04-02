from enum import Enum


class State(Enum):
    INITIAL = 0
    IMPORT = 1
    RUNNING = 2
    FINISH = 3
    EXPORT = 4
