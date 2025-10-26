import streamlit as st
from prediction import show_predict_page
from intro import show_intro_page
import account
from explore import show_explore_page
from stock_market import show_stock_market

# Initialize session state
if "page" not in st.session_state:
    st.session_state["page"] = "intro"

# Sidebar
sidebar = st.sidebar
sidebar.header('Finance app for CS majors')
sidebar.write(
    "The current salary prediction is based on StackOverflow survey data for 2024. It's an estimate.")

# Sidebar selectbox (optional)
option = sidebar.selectbox(
    "Navigate", ("🏠 Intro", "🙍‍♂️ Account", "💲  Predict",
                 "📊 Explore", "📈 Stock Market")
)

# Update session state **only if different from current**
mapping = {
    "🏠 Intro": "intro",
    "🙍‍♂️ Account": "account",
    "💲  Predict": "predict",
    "📊 Explore": "explore",
    "📈 Stock Market": "stock"
}
if st.session_state["page"] != mapping[option]:
    st.session_state["page"] = mapping[option]

# Render page based on session state
if st.session_state["page"] == "intro":
    show_intro_page()
elif st.session_state["page"] == "predict":
    show_predict_page()
elif st.session_state["page"] == "account":
    account.app()
elif st.session_state["page"] == "explore":
    show_explore_page()
elif st.session_state["page"] == "stock":
    show_stock_market()
