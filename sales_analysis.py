import pandas as pd

def load_data(path: str) -> pd.DataFrame:
    """Load the sales dataset from a CSV file."""
    df = pd.read_csv(path)
    return df

def basic_cleaning(df: pd.DataFrame) -> pd.DataFrame:
    """Apply simple cleaning steps: drop duplicates and handle missing values."""
    df = df.drop_duplicates()
    # Example: fill numeric NaNs with 0 and string NaNs with 'Unknown'
    for col in df.columns:
        if df[col].dtype.kind in "if":
            df[col] = df[col].fillna(0)
        else:
            df[col] = df[col].fillna("Unknown")
    return df

def quick_overview(df: pd.DataFrame) -> None:
    """Print basic info and summary statistics."""
    print("Shape:", df.shape)
    print("\nColumns:", df.columns.tolist())
    print("\nSummary statistics:")
    print(df.describe(include="all"))

if __name__ == "__main__":
    # Update this path with your actual CSV
    csv_path = "data/sales_data_sample.csv"
    try:
        data = load_data(csv_path)
        data = basic_cleaning(data)
        quick_overview(data)
    except FileNotFoundError:
        print(f"CSV file not found at {csv_path}. Please add your dataset to the data/ folder.")
