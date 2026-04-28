

from __future__ import annotations

from typing import TYPE_CHECKING

from delta.tables import DeltaTable

from engine.errors import LoadError

if TYPE_CHECKING:
    from pyspark.sql import DataFrame


class SoftDeleteLoader:

    def __init__(self, primary_keys: list[str]) -> None:
        """Create a loader bound to ``primary_keys``."""
        if not primary_keys:
            raise LoadError("SoftDeleteLoader requires at least one primary key.")
        self.primary_keys = primary_keys

    def _merge_condition(self) -> str:
        return " AND ".join(f"target.{k} = source.{k}" for k in self.primary_keys)

    def run(self, source: DataFrame, target_path: str) -> None:
        spark = source.sparkSession
        target = DeltaTable.forPath(spark, target_path)
        current_ts = spark.sql("SELECT current_timestamp() as ts").collect()[0].ts
        (
            target.alias("target")
            .merge(source.alias("source"), self._merge_condition())
            .whenMatchedUpdate(
                set={
                    **{col: f"source.{col}" for col in source.columns},
                    "is_deleted": "false",
                    "deleted_at": "null",
                }
            )
            .whenNotMatchedInsert(
                values={
                    **{col: f"source.{col}" for col in source.columns},
                    "is_deleted": "false",
                    "deleted_at": "null",
                }
            )
            .whenNotMatchedBySourceUpdate(
                condition="target.is_deleted = false",
                set={
                    "is_deleted": "true",
                    "deleted_at": current_ts,
                }
            )
            .execute()
        )
