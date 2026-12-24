import streamlit as st
from src.ingestion.loader import load_dataset
from src.profiling.profiler import profile_dataset
from src.cleaning.cleaner import remove_duplicate, remove_missing_values


st.set_page_config(
    page_title="DataForge AI",
    page_icon="📊",
    layout="wide"
)

st.title("📊 DataForge AI")
st.write("A simple data engineering platform for preparing and understanding datasets.")

uploaded_file = st.file_uploader(
    "Upload your dataset",
    type=["csv", "xlsx", "json"]
)

if uploaded_file is not None:
    try:
        data = load_dataset(uploaded_file)

        st.success("Dataset loaded successfully!")

        st.subheader("Dataset Preview")
        st.dataframe(data.head(10))

        profile = profile_dataset(data)

        st.subheader("Dataset Overview")

        col1, col2, col3, col4 = st.columns(4)

        total_missing = sum(profile["missing_values"].values())

        with col1:
            st.metric("Rows", profile["rows"])

        with col2:
            st.metric("Columns", profile["columns"])

        with col3:
            st.metric("Missing Values", total_missing)

        with col4:
            st.metric("Duplicate Rows", profile["duplicate_rows"])
        
        score_col1, score_col2, score_col3 = st.columns(3)

        with score_col1:
            completeness = profile["completeness_score"]
            st.metric(
                "Completeness",
                f"{completeness:.2f}%" if completeness is not None else "N/A",
            )

        with score_col2:
            uniqueness = profile["uniqueness_score"]
            st.metric(
                "Row Uniqueness",
                f"{uniqueness:.2f}%" if uniqueness is not None else "N/A",
            )

        with score_col3:
            quality = profile["quality_score"]
            st.metric(
                "Overall Quality Score",
                f"{quality:.2f}%" if quality is not None else "N/A",
            )

        st.caption(
            "Overall quality is the average of completeness (non-missing cells) "
            "and row uniqueness (the share of nonduplicate rows). Row uniqueness "
            "measures duplicate rows, not unique values in individual columns."
        )

        st.subheader("Column Information")

        column_info = {
            "Column": profile["column_names"],
            "Data Type": [
                profile["data_types"][column]
                for column in profile["column_names"]
            ],
            "Missing Values": [
                profile["missing_values"][column]
                for column in profile["column_names"]
            ]
        }

        st.dataframe(
            column_info,
            use_container_width=True,
            hide_index=True
        )

        st.subheader("Basic Statistics")

        st.dataframe(
            profile["statistics"],
            use_container_width=True
        )

        if st.button("Remove Duplicate Rows"):
            cleaned_data = remove_duplicate(data)

            rows_before = len(data)
            rows_after = len(cleaned_data)
            rows_removed = rows_before - rows_after

            st.success("Duplicate rows removed!")
            st.metric("Rows Removed", rows_removed)
            st.dataframe(cleaned_data)

            csv_data = cleaned_data.to_csv(index=False).encode("utf-8")

            st.download_button(
                label = "Download Cleaned CSV",
                data= csv_data,
                file_name = "cleaned_data.csv",
                mime= "text/csv",
                on_click= "ignore"
            )

        if st.button("Remove Missing Rows"):
            cleaned_data = remove_missing_values(data)

            rows_removed = len(data) - len(cleaned_data)

            st.success("Rows with missing values removed!")
            st.metric("Rows Removed", rows_removed)
            st.dataframe(cleaned_data)

            csv_data = cleaned_data.to_csv(index=False).encode("utf-8")

            st.download_button(
                label = "Download Cleaned CSV",
                data= csv_data,
                file_name = "missing_values_cleaned.csv",
                mime= "text/csv",
                on_click= "ignore"
            )


    except Exception as error:
        st.error(f"Could not load the dataset: {error}")
