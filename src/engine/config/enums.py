

from __future__ import annotations

from enum import StrEnum


class LoadMode(StrEnum):

    FULL = "full"
    FULL_COMPARE = "full_compare"
    SOFT_DELETE = "soft_delete"


class Layer(StrEnum):

    BRONZE = "bronze"
    SILVER = "silver"
    GOLD = "gold"


class DataType(StrEnum):

    INT = "int"
    BIGINT = "bigint"
    STRING = "string"
    BOOLEAN = "boolean"
    DATE = "date"
    TIMESTAMP = "timestamp"
    DECIMAL = "decimal"
    DOUBLE = "double"
