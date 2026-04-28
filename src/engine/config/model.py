from __future__ import annotations

import re

from pydantic import Field, field_validator, model_validator

from engine.config.base_model import ConfigBaseModel
from engine.config.enums import DataType, Layer, LoadMode

_NAME_PATTERN = re.compile(r"^[a-z][a-z0-9_]*$")


def _validate_name(value: str) -> str:
    if not _NAME_PATTERN.fullmatch(value):
        msg = (
            f"Invalid identifier {value!r}: must be lowercase, start with "
            "a letter, and contain only letters, digits, and underscores."
        )
        raise ValueError(msg)
    return value


class Column(ConfigBaseModel):

    name: str
    data_type: DataType
    nullable: bool = True
    primary_key: bool = False

    @field_validator("name")
    @classmethod
    def _check_name(cls, value: str) -> str:
        return _validate_name(value)


class Refresh(ConfigBaseModel):

    mode: LoadMode


class ModelConfig(ConfigBaseModel):

    layer: Layer
    name: str
    description: str | None = None
    refresh: Refresh
    columns: list[Column] = Field(min_length=1)

    @field_validator("name")
    @classmethod
    def _check_name(cls, value: str) -> str:
        return _validate_name(value)

    @property
    def primary_keys(self) -> list[str]:
        return [c.name for c in self.columns if c.primary_key]

    @model_validator(mode="after")
    def _validate_mode_requirements(self) -> ModelConfig:
        if (
            self.refresh.mode in (LoadMode.FULL_COMPARE, LoadMode.SOFT_DELETE)
            and not self.primary_keys
        ):
            msg = (
                f"Load mode '{self.refresh.mode.value}' requires at least one column "
                "marked primary_key: true."
            )
            raise ValueError(msg)
        return self
