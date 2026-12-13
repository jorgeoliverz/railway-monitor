import tomllib
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]
CONFIG_PATH = PROJECT_ROOT / "config" / "ingestion.toml"


def load_config() -> dict:
    """Load the ingestion configuration from a TOML file."""
    with CONFIG_PATH.open("rb") as file:
        return tomllib.load(file)