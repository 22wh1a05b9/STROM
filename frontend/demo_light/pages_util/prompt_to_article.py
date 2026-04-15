import streamlit as st
import demo_util


def main_page(topic):

    # Load model only when needed
    if "llm" not in st.session_state:
        demo_util.set_storm_runner()

    # Generate article
    article = demo_util.generate_article(topic)

    # Save article
    demo_util.save_article(topic, article)

    # Add to history
    summary = "\n".join(article.split("\n")[0:3])
    demo_util.add_to_history(topic, summary, article)

    return article
