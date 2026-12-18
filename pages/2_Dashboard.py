import pandas as pd
import streamlit as st

from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login


# NEW: Group the three Dashboard calculations in one class.
class RepositoryStats:                                                   #RepositoryStats is the class, and stats is the object created for the current selection. It keeps the filtered records and the selected values together. The Dashboard uses its three methods to display the count, average and maximum.”
    """Calculate dashboard metrics for the current selection."""

    def __init__(self, records, values):
        self.records = records
        self.values = values

    def count(self):
        return len(self.records)

    def average(self):
        return round(self.values.mean(), 2)

    def highest(self):
        return self.values.max()


st.set_page_config(page_title="Repository Dashboard", layout="wide")
require_login()
st.title("Repository Dashboard")

conn = connect_database()
try:
    df = get_all_records(conn)
finally:
    conn.close()

if df.empty:
    st.info("The database has no repository data yet.")
    st.stop()

measures = {
    "Stars": "stargazers_count",
    "Forks": "forks_count",
    "Open issues": "open_issues_count",
    "Size": "size",
}

measure = st.sidebar.selectbox("Measure", list(measures))
column = measures[measure]

languages = sorted(df["language"].dropna().unique())
language = st.sidebar.selectbox("Language", ["All languages", *languages])

if language != "All languages":
    df = df.loc[df["language"] == language].copy()

df[column] = pd.to_numeric(df[column], errors="coerce")
measured = df.dropna(subset=[column])

if measured.empty:
    st.info(f"No {measure.lower()} data for this selection.")
    st.stop()

# NEW: Create an object and use its methods to display the metrics.
stats = RepositoryStats(df, measured[column])
left, middle, right = st.columns(3)
left.metric("Repositories", stats.count())
middle.metric(f"Average {measure.lower()}", stats.average())
right.metric(f"Highest {measure.lower()}", stats.highest())

if language == "All languages":
    st.subheader(f"Average {measure.lower()} by language")
    st.bar_chart(measured.groupby("language")[column].mean())

st.subheader(f"Top 10 repositories by {measure.lower()}")
top_repos = measured.nlargest(10, column)[
    ["name", "language", column, "created_at"]
]
st.dataframe(
    top_repos.rename(columns={
        "name": "Repository",
        "language": "Language",
        column: measure,
        "created_at": "Created",
    }),
    hide_index=True,
)