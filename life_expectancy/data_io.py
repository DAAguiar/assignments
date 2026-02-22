"""
Module to handle DataFrame input/ouput
"""
from typing import Callable, Optional
from pandas import DataFrame, read_csv, read_json

OUTPUT_FILE_PATH = "./life_expectancy/data/{}_life_expectancy.csv"


data_loader = Callable[[str], DataFrame]


def tsv_file_loader(input_file_path: str) -> DataFrame:
    """ imports data from a tsv file without headers """
    return read_csv(input_file_path, sep="\t", header=0)


def json_file_loader(input_file_path: str) -> DataFrame:
    """ imports data from a json file """
    return read_json(input_file_path, orient="records")

def load_data(
    input_file_path: str, file_loader: Optional[data_loader] = tsv_file_loader
) -> DataFrame:
    """Load raw life expectancy data."""
    return file_loader(input_file_path)


def write_data(df: DataFrame, country_code: str = "PT") -> None:
    """Write cleaned data to CSV file."""
    df.to_csv(OUTPUT_FILE_PATH.format(country_code.lower()))
