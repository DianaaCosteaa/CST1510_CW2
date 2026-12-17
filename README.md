# GitHub Repository Explorer

A Streamlit app for exploring repositories from the Python organisation on GitHub. Users can register, sign in, search the data, compare repository metrics, manage records and ask an AI assistant about the dataset.

**Data source:** [GitHub API – Python organisation repositories](https://api.github.com/orgs/python/repos).

## Run locally

From the project folder, run these commands with your Python virtual environment active:

```powershell
python -m pip install -r requirements.txt
python load_data.py
streamlit run main.py
```

`load_data.py` imports the included `DATA/raw.csv` into SQLite. To fetch a fresh CSV from GitHub, run `python fetch_data.py` before `python load_data.py`. Running the loader again replaces the `records` table with the CSV data.

## Features

- **Home** provides registration and sign-in. Passwords are hashed with bcrypt.
- **Data** shows the repository records and supports search and sorting.
- **Dashboard** shows metrics and charts for stars, forks, open issues and repository size.
- **Manage** lets signed-in users add, edit and delete records.
- **Ask AI** uses Groq to answer questions based on a dataset summary.

## Configure Ask AI

Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml`. Replace the placeholder with your own Groq API key and restart Streamlit. Keep `secrets.toml` local.

## Project structure

| Path | Purpose |
|---|---|
| `fetch_data.py` | Fetches and cleans data from the GitHub API. |
| `load_data.py` | Loads the CSV into the SQLite database. |
| `main.py` and `pages/` | Provide the Streamlit interface. |
| `app_model/` | Contains database, authentication, records, session and AI logic. |
| `DATA/raw.csv` | Contains the dataset used to initialise the app. |
| `tests/test_project.py` | Contains automated project checks. |

## Run tests

```powershell
python -m pytest -q tests/test_project.py
```

The tests use temporary databases and a simulated AI client, so they run without an API key or internet access.