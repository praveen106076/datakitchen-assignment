

from __future__ import annotations

from engine.config.enums import LoadMode
from engine.errors import LoadError
from engine.load.base import Loader
from engine.load.full import FullLoader
from engine.load.full_compare import FullCompareLoader
from engine.load.soft_delete import SoftDeleteLoader


def get_loader(mode: LoadMode, primary_keys: list[str]) -> Loader:
    if mode == LoadMode.FULL:
        return FullLoader()
    if mode == LoadMode.FULL_COMPARE:
        return FullCompareLoader(primary_keys=primary_keys)
    if mode == LoadMode.SOFT_DELETE:
        return SoftDeleteLoader(primary_keys=primary_keys)
    raise LoadError(f"No loader registered for load mode {mode.value!r}.")


__all__ = [
    "FullCompareLoader",
    "FullLoader",
    "Loader",
    "SoftDeleteLoader",
    "get_loader",
]
