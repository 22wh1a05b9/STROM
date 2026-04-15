import os
import datetime
import streamlit as st
from gpt4all import GPT4All
# -------------------------
# Utility: get current demo directory
# -------------------------

def get_demo_dir() -> str:
    """
    Returns the absolute path to the demo_light folder
    (where storm.py is located).
    """
    return os.path.dirname(os.path.abspath(__file__))

# -------------------------
# Paths
# -------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DEMO_WORKING_DIR = os.path.join(BASE_DIR, "DEMO_WORKING_DIR")


# -------------------------
# File Helper (REQUIRED)
# -------------------------
class DemoFileIOHelper:
    @staticmethod
    def list_articles():
        if not os.path.exists(DEMO_WORKING_DIR):
            return []
        return sorted(os.listdir(DEMO_WORKING_DIR))

    @staticmethod
    def read_article(article_name):
        article_dir = os.path.join(DEMO_WORKING_DIR, article_name)
        article_file = os.path.join(article_dir, "article.txt")

        if os.path.exists(article_file):
            with open(article_file, "r", encoding="utf-8") as f:
                return f.read()
        return ""

    @staticmethod
    def save_article(article_name, content):
        article_dir = os.path.join(DEMO_WORKING_DIR, article_name)
        os.makedirs(article_dir, exist_ok=True)

        article_file = os.path.join(article_dir, "article.txt")
        with open(article_file, "w", encoding="utf-8") as f:
            f.write(content)


# -------------------------
# Session Helpers
# -------------------------
def clear_other_page_session_state(page_index=None):
    for key in list(st.session_state.keys()):
        if key.startswith("page"):
            del st.session_state[key]


# -------------------------
# GPT4All Runner
# -------------------------
def set_storm_runner():
    model_path = r"C:\Users\abhil\Downloads\storm\models\qwen2-1_5b-instruct-q4_0.gguf"

    if not os.path.exists(model_path):
        raise FileNotFoundError("Model file not found")

    llm = GPT4All(model_path)
    st.session_state["llm"] = llm


def generate_article(prompt):
    llm = st.session_state.get("llm")
    if llm is None:
        raise RuntimeError("LLM not initialized")

    response = llm.generate(
        f"""
Write a clear structured article with headings.
Keep it concise and factual.

Topic: {prompt}
""",
        max_tokens=250,   # lower memory usage
        temp=0.7
    )

    return response.strip()


def save_article(topic, content):
    name = topic.replace(" ", "_")[:50]
    DemoFileIOHelper.save_article(name, content)
# -------------------------
# Text Processing Helper (REQUIRED FOR UI)
# -------------------------
class DemoTextProcessingHelper:
    @staticmethod
    def preprocess_prompt(text: str) -> str:
        # Minimal preprocessing
        return text.strip()

    @staticmethod
    def postprocess_article(text: str) -> str:
        # Minimal postprocessing
        return text.strip()
# -------------------------
# UI Helper (REQUIRED FOR STREAMLIT PAGES)
# -------------------------
class DemoUIHelper:
    @staticmethod
    def st_markdown_adjust_size(content: str, font_size: int = 16):
        import streamlit as st
        st.markdown(
            f"<p style='font-size:{font_size}px'>{content}</p>",
            unsafe_allow_html=True,
        )

    @staticmethod
    def get_article_card_UI_style(boarder_color="#9AD8E1"):
        """
        Returns style dictionary for article cards.
        """
        return {
            "card": {
                "width": "100%",
                "height": "116px",
                "max-width": "640px",
                "background-color": "#FFFFF",
                "border": "1px solid #CCC",
                "padding": "20px",
                "border-radius": "5px",
                "border-left": f"0.5rem solid {boarder_color}",
                "box-shadow": "0 0.15rem 1.75rem 0 rgba(58, 59, 69, 0.15)",
                "margin": "0px",
            },
            "title": {"font-size": "17px", "color": "rgb(49, 51, 63)"},
            "text": {"font-size": "25px", "color": "rgb(49, 51, 63)"},
        }
# In demo_util.py
def add_to_history(topic, summary, full_article):
    """
    Add a topic to session history
    """
    if "search_history" not in st.session_state:
        st.session_state["search_history"] = {}

    st.session_state["search_history"][topic] = {
        "summary": summary,
        "full_article": full_article,
        "timestamp": str(datetime.datetime.now()),
    }
