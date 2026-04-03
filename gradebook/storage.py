from __future__ import annotations

import json
import logging
from pathlib import Path

logger = logging.getLogger(__name__)


def default_data_path() -> Path:
    return Path(__file__).resolve().parent / "data" / "data.json"


def load_data(path: str | Path | None = None) -> dict:
    file_path = Path(path) if path else default_data_path()
    try:
        with file_path.open("r", encoding="utf-8") as file:
            data = json.load(file)
            logger.info("Loaded data from %s", file_path)
            return data
    except FileNotFoundError:
        logger.error("Data file not found: %s", file_path)
        print(f"[WARN] Data file not found at {file_path}. Starting with empty data.")
        return {"students": [], "courses": [], "enrollments": []}
    except json.JSONDecodeError:
        logger.error("Invalid JSON in data file: %s", file_path)
        print(f"[ERROR] Invalid JSON format in {file_path}. Using empty data.")
        return {"students": [], "courses": [], "enrollments": []}


def save_data(data: dict, path: str | Path | None = None) -> None:
    file_path = Path(path) if path else default_data_path()
    file_path.parent.mkdir(parents=True, exist_ok=True)
    with file_path.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)
        logger.info("Saved data to %s", file_path)

