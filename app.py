# =====================================================
# STREAMLIT UI
#
# This file creates the frontend
# =====================================================

import streamlit as st
from dotenv import load_dotenv

load_dotenv()

from manager_agent import (
    software_development_pipeline
)

st.set_page_config(
    page_title="AI Software Development Agent",
    layout="wide"
)

st.title("🤖 AI Software Development Agent")

st.write(
    "Generate code, tests, reviews and documentation using AI agents."
)

requirement = st.text_area(
    "Enter Requirement",
    height=200,
    placeholder="Build a Python calculator"
)

if st.button("Generate Project"):

    with st.spinner("Agents Working..."):

        result = software_development_pipeline(
            requirement
        )

    st.success("Completed")

    tab1, tab2, tab3, tab4 = st.tabs(
        [
            "Code",
            "Tests",
            "Review",
            "Documentation"
        ]
    )

    with tab1:
        st.code(
            result["code"]
        )

    with tab2:
        st.code(
            result["tests"]
        )

    with tab3:
        st.markdown(
            result["review"]
        )

    with tab4:
        st.markdown(
            result["docs"]
        )