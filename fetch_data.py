"""
fetch_data.py - Week 8: get data from an API and save it as DATA/raw.csv.

Run it:  python fetch_data.py
"""

from pathlib import Path

import pandas as pd
import requests

# ---- Settings: the only part you change for your own data ------------------

URL = "https://api.github.com/orgs/python/repos"
PARAMS = {"per_page": 100}
RECORDS_KEY = None              # the key that holds the list of records (None if the reply is already a list)

RENAME = { }                      # ugly column name -> short column name

KEEP = ["name", "language", "stargazers_count", "forks_count", "open_issues_count", "size",  "created_at"]   # the columns you want
MUST_HAVE = ["language", "stargazers_count", "forks_count"]               # drop any row that is empty in these columns

RAW_FILE = Path(__file__).parent / "DATA" / "raw.csv"                    #is the one that show as where data.raw.csv is writed 

# ---- The functions ------------------------------------------------------------


def get_data(url, params):
    """Ask the API for data. Returns the JSON reply, or None if something went wrong."""
    try:
        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()          # turns 404, 500 ... into an error
        return response.json()
    except requests.RequestException as error:
        print("Could not get the data:", error)
        return None


def make_table(data, records_key):
    """Turn the JSON reply into a pandas table."""
    records = data[records_key] if records_key else data
    return pd.json_normalize(records, sep="_")      # nested {"a": {"b": 1}} becomes column a_b


def tidy_data(df):
    """Rename, keep and clean the columns."""
    df = df.rename(columns=RENAME)

    df = df[KEEP]
    df = df.dropna(subset=MUST_HAVE)
    return df


def save_data(df, path):
    """Save the table as a CSV file."""
    path.parent.mkdir(exist_ok=True)              #Create the DATA folder if it does not already exist.
    df.to_csv(path, index=False)                  #Write the table to the CSV file without adding the row index.
    print(f"Saved {len(df)} rows to {path}")      #Show how many rows were saved and where the file is located.

if __name__ == "__main__":                        #Run this block when fetch_data.py is executed directly.
    data = get_data(URL, PARAMS)                  #Request the data from the GitHub API.
    if data is not None:                          #Continue only if get_data returned data.
        table = make_table(data, RECORDS_KEY)     #Turn the API records into a pandas table.
        table = tidy_data(table)                  #Clean the table and keep the selected columns
        print(table.head())                       #Display the first five rows of the cleaned table.
        save_data(table, RAW_FILE)                #Save the entire cleaned table to DATA/raw.csv.

                                                   #.\.venv\Scripts\python.exe .\fetch_data.py