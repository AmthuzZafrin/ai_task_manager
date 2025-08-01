import streamlit as st
import pandas as pd

st.title("✅ Task Dashboard Loaded")

df = pd.read_csv("data/cleaned_task_data.csv")
st.write("Shape of data:", df.shape)
st.dataframe(df)


st.set_page_config(page_title="AI Task Manager Dashboard")

st.title("📊 AI Task Manager Dashboard")

# Load data
try:
    df = pd.read_csv("data/cleaned_task_data.csv")

    # Display the data
    st.subheader("Cleaned Task Data")
    st.dataframe(df)

except FileNotFoundError:
    st.error("❌ Cleaned task data file not found.")
except pd.errors.EmptyDataError:
    st.warning("⚠️ Cleaned task data file is empty.")


