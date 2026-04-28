

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from pyspark.sql import DataFrame


class FullLoader:


    def run(self, source: DataFrame, target_path: str) -> None:
        """Overwrite ``target_path`` with ``source``."""
        (
            source.write.format("delta")
            .mode("overwrite")
            .option("overwriteSchema", "true")
            .save(target_path)
        )
