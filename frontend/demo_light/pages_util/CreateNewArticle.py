import streamlit as st
import demo_util

def create_new_article_page():
    st.header("📝 Create New Article")

    if "runner" not in st.session_state:
        demo_util.set_storm_runner()

    topic = st.text_input("Enter your topic:")

    if st.button("Generate Article"):
        if not topic.strip():
            st.warning("Please enter a valid topic")
            return

        with st.spinner("Generating article..."):
            try:
                article_text = demo_util.generate_article(topic)
                st.subheader("📄 Generated Article")
                st.write(article_text)
                # Save automatically
                demo_util.save_article(topic, article_text)
                st.success("Article saved successfully!")
            except Exception as e:
                st.error(f"Error: {e}")
