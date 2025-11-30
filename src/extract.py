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

    profile = {
        "num_rows": df.shape[0],
        "num_columns": df.shape[1],
        "columns": df.columns.tolist(),
        "missing_values": df.isnull().sum().to_dict(),
        'summary_statistics': df.describe(include='all').to_dict()
    }

    import json
    with open('profiles/data_profile.json', 'w') as f:
        json.dump(profile, f, indent=4)

    return df