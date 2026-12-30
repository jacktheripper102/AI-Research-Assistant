import streamlit as st
from research import app

st.set_page_config(page_title="AI Research Assistant", layout="centered")

st.title("AI Research Assistant")
st.caption("Enter a topic and get a short report with sources.")

with st.form("search_form"):
    topic = st.text_input("Research topic", placeholder="e.g. Solar power in Nepal")
    clicked = st.form_submit_button("Start research", type="primary", use_container_width=True)

# Run the agent: only "Researching..." is shown
if clicked and not topic.strip():
    st.warning("Please type a topic first.")
elif clicked:
    st.session_state.pop("data", None)
    try:
        with st.spinner("Researching..."):
            st.session_state["data"] = app.invoke({"topic": topic})
    except Exception as error:
        st.error(f"Something went wrong: {error}")

# Show the result
if "data" in st.session_state:
    data = st.session_state["data"]
    links = sorted({page["url"] for page in data.get("results", [])})

    report_tab, source_tab = st.tabs(["Report", "Sources"])
    with report_tab:
        with st.container(border=True):
            st.markdown(data.get("report", ""))
        st.download_button("Download report", data.get("report", ""), "report.md")
    with source_tab:
        for link in links:
            st.markdown(f"- {link}")