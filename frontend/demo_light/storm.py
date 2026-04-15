import sys, os, json, hashlib
import streamlit as st

# ---------------- PATH SETUP ----------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.append(BASE_DIR)

from pages_util import MyArticles, prompt_to_article

st.set_page_config(
    page_title="STORM",
    layout="centered",
    page_icon="🧠"
)

USER_FILE = os.path.join(BASE_DIR, "users.json")

# ---------------- USER STORAGE ----------------
def load_users():
    if not os.path.exists(USER_FILE):
        with open(USER_FILE, "w") as f:
            json.dump({}, f)
        return {}
    with open(USER_FILE, "r") as f:
        return json.load(f)

def save_users(users):
    with open(USER_FILE, "w") as f:
        json.dump(users, f, indent=4)

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# ---------------- LOGIN PAGE ----------------
def login_page():

    st.markdown("""
    <style>
    .stApp { background: #0f0c29; }
    .block-container { padding-top: 3rem; }

    .main-card {
        width: 850px;
        margin: auto;
        margin-top: 80px;
        border-radius: 15px;
        overflow: hidden;
        box-shadow: 0 0 40px #7b2ff7;
    }

    .left-panel {
        padding: 60px;
        background: linear-gradient(135deg,#7b2ff7,#f107a3);
        color: white;
        height: 100%;
    }

    .right-panel {
        padding: 60px;
        background: #0a0a0f;
        color: white;
        height: 100%;
    }

    .stTextInput input {
        background: transparent !important;
        border-bottom: 1px solid #777 !important;
        color: black !important;
    }

    label { color: white !important; }

    .stButton button {
        background: linear-gradient(90deg,#7b2ff7,#f107a3);
        border-radius: 25px;
        border: none;
        color: white;
        font-weight: 600;
    }

    header {visibility: hidden;}
    </style>
    """, unsafe_allow_html=True)

    st.markdown('<div class="main-card">', unsafe_allow_html=True)
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="left-panel">
            <h1>WELCOME BACK!</h1>
            <p>AI-Driven Article Generation Using STORM: Retrieval and Multi-Perspective Knowledge Synthesis</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="right-panel">', unsafe_allow_html=True)

        st.subheader("Sign In")
        username = st.text_input("Username", key="login_user")
        password = st.text_input("Password", type="password", key="login_pass")

        if st.button("Login", use_container_width=True):
            users = load_users()
            if username in users and users[username]["password"] == hash_password(password):
                st.session_state["logged_in"] = True
                st.session_state["username"] = username
                st.session_state["role"] = users[username]["role"]
                st.rerun()
            else:
                st.error("Invalid username or password")

        st.markdown("---")
        st.subheader("Sign Up")

        new_user = st.text_input("Create Username", key="signup_user")
        new_pass = st.text_input("Create Password", type="password", key="signup_pass")

        if st.button("Sign Up", use_container_width=True):
            users = load_users()
            if new_user in users:
                st.warning("User already exists")
            elif not new_user or not new_pass:
                st.warning("Enter valid details")
            else:
                users[new_user] = {
                    "password": hash_password(new_pass),
                    "role": "user"
                }
                save_users(users)
                st.success("Account created! Please login.")

        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# ---------------- AUTH CHECK ----------------
if "logged_in" not in st.session_state:
    login_page()
    st.stop()

# ---------------- DASHBOARD STYLE ----------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #d7f0ea, #cce3ff);
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #1e3c72, #2a5298);
    color: white;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

.profile-card {
    background: rgba(255,255,255,0.1);
    padding: 15px;
    border-radius: 12px;
    margin-bottom: 15px;
}

.section-title {
    font-weight: bold;
    margin-top: 15px;
}

div.stButton > button {
    background: linear-gradient(90deg, #ff416c, #ff4b2b);
    color: white !important;
    border-radius: 10px;
    border: none;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
with st.sidebar:

    st.markdown("## STORM")

    st.markdown('<div class="profile-card">', unsafe_allow_html=True)
    st.markdown("### 👤 User Profile")
    st.write("**Username:**", st.session_state["username"])
    st.write("**Role:**", st.session_state["role"])
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown('<div class="section-title">📌 Navigation</div>', unsafe_allow_html=True)

    menu = st.radio(
        "",
        ["🏠 Home", "📝 Generate Article", "📚 My Articles", "👤 Profile"],
        label_visibility="collapsed"
    )

    st.markdown("---")

    if st.button("🚪 Logout", use_container_width=True):
        st.session_state.clear()
        st.rerun()

# ---------------- PAGE ROUTING ----------------

if menu == "🏠 Home":

    st.markdown(f"## 👋 Welcome , {st.session_state['username']}")
    st.markdown("### 🌪 STORM Knowledge Curation System")

    st.markdown("---")

    st.markdown("## 📘 About STORM")

    st.write("""
    STORM (Synthesis of Topic Outlines through Retrieval and Multi-perspective Question Asking)
    is an advanced knowledge curation system designed to automatically generate
    comprehensive, Wikipedia-style articles from scratch.
    """)

    st.markdown("## 🧠 Core Idea")

    st.write("""
    Unlike traditional text generation systems, STORM focuses on the
    **pre-writing stage** of content creation.

    It works by:

    • Simulating expert-level multi-perspective dialogue  
    • Asking structured questions about a topic  
    • Retrieving information from reliable online sources  
    • Generating a structured outline  
    • Producing a well-organized final article  
    """)

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 🔍 Retrieval-Based Research")
        st.write("""
        STORM retrieves trusted external information before writing.
        This improves factual accuracy and reduces hallucinations.
        """)

        st.markdown("### 🗂 Structured Outline Generation")
        st.write("""
        Instead of directly generating long text,
        STORM first builds a detailed outline,
        ensuring logical flow and topic coverage.
        """)

    with col2:
        st.markdown("### 💬 Multi-Perspective Question Asking")
        st.write("""
        The system simulates diverse expert viewpoints
        to explore a topic deeply before final writing.
        """)

        st.markdown("### ⚙ System Status")
        st.success("Knowledge Curation Engine: Active")
        st.info("Mode: Outline → Article Pipeline")
        st.success("LLM Integration: Enabled")

    st.markdown("---")

    st.markdown("""
    🚀 **Project Objective:**  
    To build an intelligent knowledge synthesis platform
    that generates reliable, structured, and research-driven articles
    using multi-step reasoning and retrieval.
    """)

elif menu == "📝 Generate Article":

    st.title("🧠 AI Article Generator")

    st.markdown("""
    Generate **Wikipedia-style structured articles** using the STORM knowledge synthesis system.
    
    The system will:
    - 🔍 Research the topic
    - 💬 Simulate expert discussions
    - 🗂 Build an outline
    - ✍ Generate the final article
    """)

    st.markdown("---")

    # ---------------- TOPIC INPUT ----------------

    topic = st.text_input(
        "📌 Enter Topic",
        placeholder="Example: Impact of Artificial Intelligence in Healthcare"
    )

    col1, col2 = st.columns(2)

    with col1:
        depth = st.selectbox(
            "Research Depth",
            ["Basic", "Standard", "Deep Research"]
        )

    with col2:
        perspective = st.selectbox(
            "Perspective Mode",
            ["General", "Academic", "Industry", "Multi-Expert"]
        )

    st.markdown("---")

    generate = st.button("🚀 Generate Article", use_container_width=True)

    # ---------------- GENERATION ----------------

    if generate and topic:

        st.session_state["current_topic"] = topic

        with st.spinner("STORM is researching the topic..."):

            # Fake pipeline steps (visual explanation)
            progress = st.progress(0)

            st.write("🔍 Collecting information from web sources...")
            progress.progress(20)

            st.write("💬 Simulating expert discussions...")
            progress.progress(40)

            st.write("🗂 Generating structured outline...")
            progress.progress(60)

            st.write("✍ Writing article sections...")
            progress.progress(80)

            article = prompt_to_article.main_page(topic)

            progress.progress(100)

        st.success("Article Generated Successfully!")

        st.markdown("---")

        # ---------------- ARTICLE OUTPUT ----------------

        st.markdown("## 📄 Generated Article")

        st.write(article)

        st.markdown("---")

        # ---------------- DOWNLOAD OPTIONS ----------------

        colA, colB = st.columns(2)

        with colA:
            st.download_button(
                "⬇ Download as TXT",
                article,
                file_name=f"{topic}.txt"
            )

        with colB:
            st.download_button(
                "⬇ Download as Markdown",
                article,
                file_name=f"{topic}.md"
            )

    elif generate and not topic:
        st.warning("Please enter a topic first.")

    st.markdown("---")

    # ---------------- INFO PANEL ----------------

    st.markdown("## ⚙ How STORM Generates Articles")

    st.write("""
    1️⃣ **Topic Analysis** – The LLM analyzes the topic and identifies key domains.

    2️⃣ **Multi-Perspective Question Generation** – The system asks research questions from multiple expert viewpoints.

    3️⃣ **Internet Retrieval** – Information is collected from external sources.

    4️⃣ **Outline Generation** – A structured article outline is created.

    5️⃣ **Article Writing** – The LLM generates the final article section by section.
    """)


elif menu == "📚 My Articles":

    st.title("My Articles")
    MyArticles.my_articles_page()

elif menu == "👤 Profile":

    st.markdown("## 👤 User Profile")
    st.markdown("---")

    username = st.session_state["username"]
    role = st.session_state["role"]


    # Load history
    history_file = os.path.join(BASE_DIR, "article_history.json")

    if os.path.exists(history_file):
        with open(history_file, "r") as f:
            history = json.load(f)
    else:
        history = []

    total_articles = len(history)

    # Profile Overview Card
    col1, col2 = st.columns([1,2])

    with col1:
        st.markdown("### 🧾 Basic Info")
        st.write("**Username:**", username)
        st.write("**Role:**", role)
        st.write("**Account Status:** Active")
        st.write("**Total Articles Generated:**", total_articles)

    with col2:
        st.markdown("### 📊 Activity Overview")

        st.metric("Articles Created", total_articles)
        st.metric("Current Session Topic",
                  st.session_state.get("current_topic", "None"))

    st.markdown("---")

    # Recent Articles
    st.markdown("### 📚 Recent Articles")

    if history:
        for i, item in enumerate(reversed(history[-5:]), 1):
            st.write(f"{i}. {item}")
    else:
        st.info("No articles generated yet.")

    st.markdown("---")

    # Account Controls
    st.markdown("### ⚙ Account Settings")

    colA, colB = st.columns(2)

    with colA:
        if st.button("🔐 Change Password"):
            st.info("Password update feature coming soon.")

    with colB:
        if st.button("🗑 Clear Article History"):
            if os.path.exists(history_file):
                os.remove(history_file)
                st.success("Article history cleared.")
                st.rerun()

