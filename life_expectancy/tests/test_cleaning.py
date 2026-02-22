"""Tests for the cleaning module"""

import pandas as pd

from . import FIXTURES_DIR

from life_expectancy.full_orchestration import life_expectancy_orchestration
from life_expectancy.cleaning import LifeExpectancyOperationsTSV
from life_expectancy.countries import Region


def test_clean_data(
    pt_life_expectancy_expected: pd.DataFrame
):
    """Run the `clean_data` function and compare the output to the expected output"""

    region = Region["PT"]

    pt_life_expectancy_actual = life_expectancy_orchestration(
        country_code=region,
        operations=LifeExpectancyOperationsTSV,
        input_file_path=FIXTURES_DIR / "eu_life_expectancy_raw.tsv",
    )

    pd.testing.assert_frame_equal(
        pt_life_expectancy_actual, pt_life_expectancy_expected
    )
