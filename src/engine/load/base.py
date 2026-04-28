

from __future__ import annotations

from typing import TYPE_CHECKING, Protocol

if TYPE_CHECKING:
    from pyspark.sql import DataFrame


class Loader(Protocol):

    def run(self, source: DataFrame, target_path: str) -> None:
        ...
