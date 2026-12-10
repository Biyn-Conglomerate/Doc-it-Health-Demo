import json
from pathlib import Path
from typing import Any

DEMO_DATA_DIR = Path(__file__).resolve().parent.parent / "demo-data"


def load_json(filename: str) -> Any:
    path = DEMO_DATA_DIR / filename
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def save_json(filename: str, data: Any) -> None:
    path = DEMO_DATA_DIR / filename
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
