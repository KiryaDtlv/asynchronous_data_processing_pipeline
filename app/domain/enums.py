from enum import Enum


class ItemStatus(str, Enum):
    RAW = "RAW"
    PROCESSED = "PROCESSED"
