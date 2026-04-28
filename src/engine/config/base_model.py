

from __future__ import annotations

from pydantic import BaseModel, ConfigDict


class ConfigBaseModel(BaseModel):

    model_config = ConfigDict(
        extra="forbid",
        use_enum_values=False,
        frozen=False,
    )
