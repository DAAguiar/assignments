"""
Module to handle full data orchestration
"""
import argparse
from typing import Optional
from pandas import DataFrame

from life_expectancy.countries import Region
from life_expectancy.cleaning import LifeExpectancyOperations, LifeExpectancyOperationsTSV, LifeExpectancyOperationsJSON

def life_expectancy_orchestration(
    country_code: Region = Region.PT,
    operations: Optional[LifeExpectancyOperations] = LifeExpectancyOperationsTSV,
    input_file_path=None,
) -> DataFrame:
    """Performs whole orchestrantion pipeline for life_expectancy data."""
    lifeExpectancyOperations = operations(input_file_path)  # pylint: disable=invalid-name

    df_filtered = lifeExpectancyOperations.filter_region(country_code)

    return df_filtered

if __name__ == "__main__":
    # pragma: no cover
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "country_code", help="country code", nargs="?", type=str, default="PT"
    )
    args = parser.parse_args()

    region = Region[args.country_code]

    #TSV
    final_df = life_expectancy_orchestration(country_code=region,
                                  operations=LifeExpectancyOperationsTSV)

    # JSON
    final_df = life_expectancy_orchestration(
        country_code=region,
        operations = LifeExpectancyOperationsJSON
    )

    print(final_df)
