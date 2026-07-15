import streamlit as st
from graph.graph import graph

st.set_page_config(page_title="AI Research Agent", layout="wide")

st.title("🔍 Autonomous Research + Report Agent")
st.write("Generate structured research reports from any topic.")

# Input
topic = st.text_input("Enter your research topic:", placeholder="e.g. AI startups in Pakistan")

run_button = st.button("Generate Report")

if run_button:
    if not topic.strip():
        st.warning("Please enter a valid topic.")
    else:
        with st.spinner("Running research pipeline..."):
            try:
                result = graph.invoke({
                    "input": topic
                })  # type: ignore

                report = result.get("report", "No report generated.")

                st.success("Report Generated!")

                st.subheader("📄 Final Report")
                st.write(report)

            except Exception as e:
                st.error(f"Error: {str(e)}")