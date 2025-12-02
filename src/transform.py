import pandas as pd

def transform_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Transform the extracted data by cleaning and preparing it.

    Parameters:
    filename (str): The name of the CSV file to transform.

    Returns:
    pd.DataFrame: The transformed data as a DataFrame.
    """
    df = df.copy()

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