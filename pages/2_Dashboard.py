import pandas as pd
import streamlit as st

from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login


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

left, middle, right = st.columns(3)
left.metric("Repositories", len(df))
middle.metric(f"Average {measure.lower()}", round(measured[column].mean(), 2))
right.metric(f"Highest {measure.lower()}", measured[column].max())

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