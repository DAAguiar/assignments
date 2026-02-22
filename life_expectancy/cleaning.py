'''
    Module to import and clean eu_life_expectancy_raw
'''

# pylint: disable=protected-access

from typing import Optional, Protocol
from numpy import nan
from pandas import DataFrame, melt

from life_expectancy.countries import Region
from life_expectancy.data_io import json_file_loader, tsv_file_loader

class LifeExpectancyOperations(Protocol):
    '''Class to handle life expectancy data loading, cleaning, and saving operations.'''
    # pylint: disable=too-few-public-methods
    def __init__(self, input_file_path: Optional[str] = None) -> None:
        ...

    def filter_region(self, country_code: Region = Region.PT) -> DataFrame:
        ...

class LifeExpectancyOperationsTSV():
    '''Class to handle life expectancy data loading, cleaning, and saving operations.'''

    # pylint: disable=too-few-public-methods
    INPUT_FILE_PATH = "./life_expectancy/data/eu_life_expectancy_raw.tsv"
    
    def __init__(self, input_file_path: Optional[str] = None):
        self.input_file_path = input_file_path or self.INPUT_FILE_PATH
        self.raw_df = tsv_file_loader(self.input_file_path)

        self.clean_df: DataFrame = self._clean_data()
        self.filtered_df: DataFrame

    def _unpivot_years(self, df: DataFrame, year_columns: str, variable_columns: str):
        '''Transform year columns into rows.'''
        return melt(df, id_vars=variable_columns, value_vars=year_columns, var_name='year')

    def _seperate_and_rename_categories(self, df: DataFrame, variable_columns: str):
        '''Split combined category column into separate unit, sex, age, and region columns.'''
        df[['unit','sex','age','geo\time']] = df[variable_columns[0]].str.split(',',expand=True)
        
        df = df.drop(variable_columns[0],axis=1)
        
        df = df.rename(columns={"geo\time":'region'})

        df = df.reindex(columns=['unit','sex','age','region', 'year', 'value'])
        
        return df
    
    def _cast_numeric_fields(self, df:DataFrame):
        '''Convert year and value columns to appropriate numeric types.'''
        df['year'] = df['year'].astype("int")
        df['value'] = df['value'].str.extract(r'(\d+(?:\.\d+)?)', expand=False)
        df['value'] = df['value'].replace(":", nan)
        df['value'] = df['value'].replace("...", nan)
        df['value'] = df['value'].astype("float")
        return df 

    def _clean_data(self) -> DataFrame:
        '''Apply all cleaning transformations to the raw data.'''
        df = self.raw_df

        columns = df.columns
        year_columns = columns[1:]
        variable_columns = columns[:1]

        df_unpivot = self._unpivot_years(df, year_columns, variable_columns)

        df_unpivot = self._seperate_and_rename_categories(df_unpivot, variable_columns)

        df_unpivot = self._cast_numeric_fields(df_unpivot)        

        df_unpivot = df_unpivot.dropna()

        return df_unpivot
    
    def filter_region(self, country_code: Region = Region.PT) -> DataFrame:
        self.filtered_df = self.clean_df[self.clean_df['region'] == country_code.name]

        self.filtered_df = self.filtered_df.reset_index(drop=True)

        return self.filtered_df    
    
class LifeExpectancyOperationsJSON():
    '''Class to handle life expectancy data loading, cleaning, and saving operations.'''
    # pylint: disable=too-few-public-methods

    INPUT_FILE_PATH = "./life_expectancy/data/eurostat_life_expect.json"

    def __init__(self, input_file_path: Optional[str] = None):
        self.input_file_path = input_file_path or self.INPUT_FILE_PATH
        self.raw_df = json_file_loader(self.input_file_path)

        self.clean_df: DataFrame = self._clean_data()
        self.filtered_df: DataFrame

    def _clean_data(self) -> DataFrame:
        """ Drops extra columns and renames life_expectancy"""
        df_cleaned = self.raw_df.drop(labels=["flag", "flag_detail"],axis=1)
        return df_cleaned.rename(columns={"life_expectancy":'value', 'country':'region'}) 

    def filter_region(self, country_code: Region = Region.PT) -> DataFrame:
        self.filtered_df = self.clean_df[self.clean_df['region'] == country_code.name]

        self.filtered_df = self.filtered_df.reset_index(drop=True)

        return self.filtered_df    