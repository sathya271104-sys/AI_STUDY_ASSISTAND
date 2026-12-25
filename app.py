"""Main Streamlit entry point for Data Analytics Assistant."""

import streamlit as st

from src.config import APP_ICON, APP_TITLE
from ui import (
    chatbot_page,
    data_analysis_page,
    learning_page,
    python_page,
    sql_page,
)
from ui.components import render_api_status_badge, render_sidebar_header
from ui.styles import apply_custom_styles

# Page mapping keeps navigation clean and easy to extend
PAGES = {
    "💬 AI Chatbot": chatbot_page.render,
    "🐍 Python Assistant": python_page.render,
    "🗄️ SQL Assistant": sql_page.render,
    "📊 Data Analysis": data_analysis_page.render,
    "🎓 Learning Assistant": learning_page.render,
}


def main() -> None:
    """Configure the dashboard layout, sidebar navigation, and active page."""
    st.set_page_config(
        page_title=APP_TITLE,
        page_icon=APP_ICON,
        layout="wide",
        initial_sidebar_state="expanded",
    )

    apply_custom_styles()

    with st.sidebar:
        render_sidebar_header()

        selected_page = st.radio(
            "Navigation",
            list(PAGES.keys()),
            label_visibility="collapsed",
        )

        st.divider()
        render_api_status_badge()

        st.divider()
        st.caption(
            "🔒 Your OpenAI API key stays inside your local `.env` file "
            "and is never shown in the browser."
        )

    # Render the selected feature page
    PAGES[selected_page]()


if __name__ == "__main__":
    main()
