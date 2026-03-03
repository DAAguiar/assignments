"""Pytest configuration file"""
import pandas as pd
import pytest

from . import FIXTURES_DIR

# pylint: disable=trailing-whitespace


@pytest.fixture(scope="session")
def pt_life_expectancy_expected() -> pd.DataFrame:
    """Fixture to load the expected output of the cleaning script"""
    return pd.read_csv(FIXTURES_DIR / "eu_life_expectancy_expected.csv")
