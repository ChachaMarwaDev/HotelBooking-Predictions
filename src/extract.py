from src.config import DATA_DIR
import pandas as pd

def extract_data(filename: str) -> pd.DataFrame:
    """
    Extract data from a CSV file and return it as a pandas DataFrame.

    Parameters:
    filename (str): The name of the CSV file.

    Returns:
    pd.DataFrame: The extracted data as a DataFrame.
    """
    file_path = DATA_DIR / filename
    print('Extracting data from: ', file_path.resolve())

    df = pd.read_csv(file_path)


    return df