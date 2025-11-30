from src.extract import extract_data
import pandas as pd

def transform_data(filename: str) -> pd.DataFrame:
    """
    Transform the extracted data by cleaning and preparing it.

    Parameters:
    filename (str): The name of the CSV file to transform.

    Returns:
    pd.DataFrame: The transformed data as a DataFrame.
    """
    df = extract_data(filename)
    df = df.copy()

    

    return df