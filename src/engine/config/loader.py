

from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml
from pydantic import ValidationError

from engine.config.model import ModelConfig
from engine.errors import ConfigError


def load_config(path: Path | str) -> ModelConfig:
    path = Path(path)
    if not path.exists():
        raise ConfigError(f"Config file not found: {path}")

    with path.open() as f:
        raw: Any = yaml.safe_load(f)

    if not isinstance(raw, dict):
        raise ConfigError(
            f"Config file must contain a YAML mapping, got {type(raw).__name__}.",
            source=str(path),
        )

    try:
        return ModelConfig(**raw)
    except ValidationError as e:
        raise ConfigError(str(e), source=str(path)) from e
