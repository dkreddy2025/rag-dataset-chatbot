import pandas as pd


def load_and_clean_dataset(file_path: str) -> pd.DataFrame:
    if file_path.endswith(".csv"):
        df = pd.read_csv(file_path)
    elif file_path.endswith(".json"):
        df = pd.read_json(file_path)
    else:
        raise ValueError("Unsupported file format. Please provide a CSV or JSON file.")

    df = df.dropna(how="all").fillna("")
    df = df.drop_duplicates().reset_index(drop=True)
    df = df[df.apply(lambda row: any(str(val).strip() != "" for val in row), axis=1)].reset_index(drop=True)
    return df