import streamlit as st
import requests
import pandas as pd
import io

API_URL = "http://127.0.0.1:8000/query"

st.set_page_config(
    page_title="SQL Generation Assistant",
    page_icon="🗄️",
    layout="wide"
)

st.title("SQL Generation Assistant")
st.caption("Convert natural language queries into SQL queries and view the results.")

# Input and button
col1, col2 = st.columns([5, 1])

with col1:
    question = st.text_input(
        "Ask your question",
        placeholder="Example: Show all employees"
    )

with col2:
    st.write("")  # Align button with textbox
    generate = st.button(
        "Generate SQL",
        use_container_width=True,
        disabled=not question.strip()
    )

if generate:

    if not question.strip():
        st.warning("Please enter a question.")
        st.stop()

    try:
        with st.spinner("Generating SQL..."):

            response = requests.post(
                API_URL,
                json={"question": question},
                timeout=30
            )

        data = response.json()

    except requests.exceptions.ConnectionError:
        st.error("Unable to connect to the backend. Please start the FastAPI server.")
        st.stop()

    except requests.exceptions.Timeout:
        st.error("The request timed out. Please try again.")
        st.stop()

    except Exception as e:
        st.error(f"Unexpected error: {e}")
        st.stop()

    if data["success"]:

        st.success("Query executed successfully.")

        st.subheader("Generated SQL")
        st.code(data["generated_sql"], language="sql")

        st.subheader("Explanation")
        st.write(data["explanation"])

        st.subheader("Results")

        if data["results"]:

            df = pd.DataFrame(
                data["results"],
                columns=data["columns"]
            )

            st.dataframe(df, use_container_width=True)

            st.caption(f"Total records: {len(df)}")

            csv_buffer = io.StringIO()
            df.to_csv(csv_buffer, index=False)

            st.download_button(
                label="Download Results (CSV)",
                data=csv_buffer.getvalue(),
                file_name="query_results.csv",
                mime="text/csv",
                use_container_width=True
            )

        else:
            st.info("No records found.")

    else:
        st.error(data.get("message", "Something went wrong."))

        if "error" in data:
            with st.expander("Technical Details"):
                st.code(data["error"])