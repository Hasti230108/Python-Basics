import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="CSV Checker & Cleaner",
    page_icon="📊",
    layout="wide"
)

st.title("📊 CSV Checker & Cleaner")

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
    st.dataframe(df.head(10), use_container_width=True)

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


st.divider()

st.subheader("🧹 Clean Your Dataset")

remove_duplicates = st.checkbox(
    "Remove duplicate rows",
    value=True
)

missing_strategy = st.selectbox(
    "How should missing values be handled?",
    [
        "Leave unchanged",
        "Remove rows with missing values",
        "Fill missing values automatically"
    ]
)

if st.button("🧹 Clean Dataset"):

    cleaned_df = df.copy()

    # Remove Duplicates
    if remove_duplicates:
        cleaned_df = cleaned_df.drop_duplicates()

    # Handle Missing Values
    if missing_strategy == "Remove rows with missing values":
        cleaned_df = cleaned_df.dropna()

    elif missing_strategy == "Fill missing values automatically":

        for column in cleaned_df.columns:

            if cleaned_df[column].isnull().any():

                if pd.api.types.is_numeric_dtype(cleaned_df[column]):
                    cleaned_df[column] = cleaned_df[column].fillna(
                        cleaned_df[column].mean()
                    )

                else:
                    mode_values = cleaned_df[column].mode()

                    if not mode_values.empty:
                        cleaned_df[column] = cleaned_df[column].fillna(
                            mode_values[0]
                        )

    st.success("Dataset cleaned successfully!")

    st.subheader("Cleaned Dataset")
    st.dataframe(cleaned_df, use_container_width=True)

    st.write("Original Shape:", df.shape)
    st.write("Cleaned Shape:", cleaned_df.shape)


    # Download Cleaned CSV
    csv_data = cleaned_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="⬇️ Download Cleaned CSV",
        data=csv_data,
        file_name="cleaned_dataset.csv",
        mime="text/csv"
    )
