import streamlit as st
import pandas as pd


st.set_page_config(page_title="Streamlit Check", page_icon="✅")


def reset_app():
    st.session_state.sidebar_text = ""
    st.session_state.counter = 0


st.title("Streamlit is working ✅")
st.write("The Streamlit CLI and this application loaded successfully.")

st.subheader("How to use this app")
st.markdown(
    """
1. Enter text in the sidebar to display it here.
2. Use **Increment counter** to update the metric.
3. Select **Clear text and reset counter** to restore both controls.
4. Review the sample line chart.
5. Upload a CSV file to view its data in a table.
"""
)

sidebar_text = st.sidebar.text_input(
    "Enter text", key="sidebar_text", placeholder="Type something here"
)
st.subheader("Sidebar input")
st.write(sidebar_text or "No text entered yet.")

if st.button("Increment counter"):
    st.session_state.counter = st.session_state.get("counter", 0) + 1

st.metric("Button clicks", st.session_state.get("counter", 0))

st.button("Clear text and reset counter", on_click=reset_app)

st.subheader("Sample data visualization")
chart_data = pd.DataFrame(
    {
        "Visits": [12, 18, 15, 24, 30, 27, 36],
        "Sign-ups": [3, 5, 4, 8, 10, 9, 13],
    },
    index=pd.date_range("2026-01-01", periods=7, freq="D"),
)
st.line_chart(
    chart_data,
    alt="Visits and sign-ups generally increase over the seven-day sample period.",
)

st.subheader("CSV file upload")
uploaded_file = st.file_uploader("Upload a CSV file", type="csv")

if uploaded_file is not None:
    try:
        uploaded_data = pd.read_csv(uploaded_file)
        st.success(f"Loaded {uploaded_file.name}")
        st.dataframe(
            uploaded_data,
            width="stretch",
            alt=f"Uploaded CSV data from {uploaded_file.name}",
        )
    except (pd.errors.ParserError, UnicodeDecodeError) as error:
        st.error(f"Unable to read the CSV file: {error}")
