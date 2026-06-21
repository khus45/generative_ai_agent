import streamlit as st

from utils.data_loader import load_data
from utils.cleaner import clean_data

from supervisor import supervisor

from agents.data_agent import data_agent
from agents.eda_agent import eda_agent
from agents.chart_agent import chart_agent
from agents.insights_agent import insight_agent


# -----------------------------
# PAGE CONFIG
# -----------------------------

st.set_page_config(
    page_title="AI Data Analyst",
    page_icon="📊",
    layout="wide"
)

st.title("🤖 AI Data Analyst")
st.markdown("Upload a dataset and ask questions.")


# -----------------------------
# SIDEBAR
# -----------------------------

st.sidebar.header("Upload Dataset")

uploaded_file = st.sidebar.file_uploader(
    "Choose CSV File",
    type=["csv"]
)


# -----------------------------
# LOAD DATA
# -----------------------------

if uploaded_file:

    try:

        df = load_data(uploaded_file)

        df = clean_data(df)

        st.success("Dataset Loaded Successfully ✅")

        # -----------------------------
        # DATA OVERVIEW
        # -----------------------------

        tab1, tab2, tab3 = st.tabs(
            [
                "📋 Overview",
                "🤖 AI Assistant",
                "📈 Analysis"
            ]
        )

        with tab1:

            st.subheader("Dataset Preview")

            st.dataframe(df.head())

            col1, col2, col3, col4 = st.columns(4)

            col1.metric(
                "Rows",
                df.shape[0]
            )

            col2.metric(
                "Columns",
                df.shape[1]
            )

            col3.metric(
                "Missing Values",
                int(df.isnull().sum().sum())
            )

            col4.metric(
                "Duplicate Rows",
                int(df.duplicated().sum())
            )

            st.subheader("Column Types")

            st.dataframe(
                df.dtypes.astype(str)
            )

        # -----------------------------
        # AI ASSISTANT
        # -----------------------------

        with tab2:

            st.subheader("Ask Questions")

            question = st.text_input(
                "Enter your question"
            )

            if question:

                selected_agent = supervisor(
                    question
                )

                st.info(
                    f"Supervisor selected: {selected_agent}"
                )

                # DATA AGENT

                if selected_agent == "data":

                    result = data_agent(df)

                    st.write(result)

                # EDA AGENT

                elif selected_agent == "eda":

                    result = eda_agent(df)

                    st.text(result)

                # CHART AGENT

                elif selected_agent == "chart":

                    fig = chart_agent(df)

                    st.plotly_chart(
                        fig,
                        use_container_width=True
                    )

                # INSIGHT AGENT

                elif selected_agent == "insight":

                    result = insight_agent(df)

                    st.write(result)

        # -----------------------------
        # ANALYSIS TAB
        # -----------------------------

        with tab3:

            st.subheader("Quick Statistics")

            st.dataframe(
                df.describe()
            )

            st.subheader(
                "Missing Values Per Column"
            )

            st.dataframe(
                df.isnull().sum()
            )

            st.subheader(
                "Dataset Sample"
            )

            st.dataframe(
                df.sample(
                    min(10, len(df))
                )
            )

    except Exception as e:

        st.error(
            f"Error Loading File: {e}"
        )

else:

    st.info(
        "Please upload a CSV file to begin."
    )
