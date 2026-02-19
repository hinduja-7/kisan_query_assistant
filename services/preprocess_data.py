import pandas as pd
import json

def preprocess_data():
    """
    Preprocesses the raw KCC data by loading the CSV, removing duplicates and null values,
    and saving the cleaned data as CSV and JSON.
    """
    # Load raw data
    df = pd.read_csv('data/raw_kcc.csv')

    # Remove null values
    df.dropna(inplace=True)

    # Remove duplicates
    df.drop_duplicates(inplace=True)

    # Save cleaned CSV
    df.to_csv('data/clean_kcc.csv', index=False)

    # Convert to list of dicts for JSON
    qa_pairs = df.to_dict('records')

    # Save as JSON
    with open('data/kcc_qa_pairs.json', 'w') as f:
        json.dump(qa_pairs, f, indent=4)

    print("Data preprocessing completed. Files saved: clean_kcc.csv and kcc_qa_pairs.json")

if __name__ == "__main__":
    preprocess_data()