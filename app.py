import pandas as pd
import streamlit as st

st.set_page_config(page_title="Data Apps Dashboard", page_icon="📊", layout="wide")

PROJECTS = [
    {"name": "Task Tracker", "language": "Python", "status": "In Progress", "team": "Backend"},
    {"name": "Student Portal", "language": "JavaScript", "status": "Completed", "team": "Web"},
    {"name": "Inventory Manager", "language": "Python", "status": "Planning", "team": "Backend"},
    {"name": "Mobile Banking Demo", "language": "Java", "status": "In Progress", "team": "Mobile"},
    {"name": "Weather Dashboard", "language": "Python", "status": "Completed", "team": "Data"},
    {"name": "E-commerce UI", "language": "JavaScript", "status": "Planning", "team": "Web"},
]

st.title("📊 Data Apps Project Dashboard")
st.caption("A simple Streamlit dashboard for viewing and filtering software projects.")

df = pd.DataFrame(PROJECTS)

with st.sidebar:
    st.header("Filters")
    languages = ["All"] + sorted(df["language"].unique().tolist())
    selected_language = st.selectbox("Programming language", languages)

filtered = df if selected_language == "All" else df[df["language"] == selected_language]

c1, c2, c3 = st.columns(3)
c1.metric("Total projects", len(filtered))
c2.metric("Completed", int((filtered["status"] == "Completed").sum()))
c3.metric("In progress", int((filtered["status"] == "In Progress").sum()))

st.subheader("Projects")
st.dataframe(filtered, use_container_width=True, hide_index=True)

st.subheader("Projects by status")
status_counts = filtered["status"].value_counts()
st.bar_chart(status_counts)

st.info("Use the filter in the left sidebar to display projects by programming language.")
