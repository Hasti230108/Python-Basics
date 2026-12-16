import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="CSV Health Checker",
    page_icon="📊",
    layout="wide"
)

st.title("📊 CSV Health Checker & Cleaner")

st.write(
    "Upload your CSV file, inspect its data quality, "
    "and clean it easily."
)

st.divider()

uploaded_file = st.file_uploader(
    "Upload your CSV file",
    type=["csv"]
)

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.success("CSV file uploaded successfully!")

    st.subheader("Dataset Preview")
    st.dataframe(df.head(10))

    st.write("Dataset Shape:", df.shape)
    st.write("Total Rows:", df.shape[0])
    st.write("Total Columns:", df.shape[1])

st.divider()

st.subheader("🔍 Data Quality Analysis")

# Missing Values
st.write("### Missing Values")

missing_values = df.isnull().sum()

missing_report = pd.DataFrame({
    "Column": missing_values.index,
    "Missing Values": missing_values.values
})

st.dataframe(missing_report, use_container_width=True)

# Duplicate Records
st.write("### Duplicate Records")

duplicate_count = df.duplicated().sum()

col1, col2 = st.columns(2)

with col1:
    st.metric("Missing Values", int(missing_values.sum()))

with col2:
    st.metric("Duplicate Rows", int(duplicate_count))
