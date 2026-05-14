"""Pytest fixtures for {{PROJECT_NAME}}."""
import sys
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))


@pytest.fixture
def project_root() -> Path:
    return PROJECT_ROOT


@pytest.fixture
def data_dir() -> Path:
    d = PROJECT_ROOT / "data"
    d.mkdir(exist_ok=True)
    return d


@pytest.fixture
def output_dir() -> Path:
    d = PROJECT_ROOT / "output"
    d.mkdir(exist_ok=True)
    return d