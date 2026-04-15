import os
import streamlit as st
from streamlit_card import card
import demo_util

def my_articles_page():
    # Sidebar return button
    with st.sidebar:
        _, return_button_col = st.columns([2, 5])
        with return_button_col:
            if st.button("Select another article", disabled="page2_selected_my_article" not in st.session_state):
                if "page2_selected_my_article" in st.session_state:
                    del st.session_state["page2_selected_my_article"]
                st.rerun()

    # List available articles
    articles_list = demo_util.DemoFileIOHelper.list_articles()
    if not articles_list:
        st.info("No articles found. Start your first research!")
        return

    columns = st.columns(3)

    for idx, article_name in enumerate(articles_list):
        col = columns[idx % 3]
        with col:
            hasClicked = card(
                title="My Article",
                text=article_name.replace("_", " "),
                image=None,
                styles=demo_util.DemoUIHelper.get_article_card_UI_style(),
            )
            if hasClicked:
                st.session_state["page2_selected_my_article"] = article_name
                st.rerun()

    # Display selected article
    if "page2_selected_my_article" in st.session_state:
        article_name = st.session_state["page2_selected_my_article"]
        content = demo_util.DemoFileIOHelper.read_article(article_name)
        st.subheader(article_name.replace("_", " "))
        st.write(content)
