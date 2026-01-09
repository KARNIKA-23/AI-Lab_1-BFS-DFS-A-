import streamlit as st

st.set_page_config(
    page_title="AI Puzzle Hub",
    page_icon="🎮",
    layout="centered",
    initial_sidebar_state="expanded",
)

# HIGH CONTRAST & CLEAN UI - CUSTOM CSS (Shared Theme)
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@400;600;800&display=swap');
    
    body {
        font-family: 'Outfit', sans-serif;
        background-color: #0b1121;
        color: #ffffff;
    }
    .stApp {
        background-image: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
    }
    h1 {
        font-family: 'Outfit', sans-serif;
        font-weight: 800;
        color: #60a5fa;
        text-align: center;
        text-shadow: 0 2px 4px rgba(0,0,0,0.3);
    }
    h3 {
        color: #e2e8f0;
        text-align: center;
    }
    .stButton>button {
        background: linear-gradient(to right, #3b82f6, #2563eb);
        color: white;
        border: none;
        border-radius: 8px;
        font-weight: 600;
        width: 100%;
    }
</style>
""", unsafe_allow_html=True)

st.title("🎮 AI Puzzle Hub")
st.markdown("### Welcome to your AI Gaming Center")

st.markdown("---")

col1, col2, col3 = st.columns(3)

with col1:
    st.image("https://img.icons8.com/color/480/puzzle.png", width=100)
    st.subheader("8-Puzzle")
    st.caption("Sliding tile logic puzzle.")

with col2:
    st.image("https://img.icons8.com/fluency/480/sudoku.png", width=100)
    st.subheader("Sudoku")
    st.caption("Number placement brain teaser.")

with col3:
    st.image("https://img.icons8.com/3d-fluency/480/labyrinth.png", width=100)
    st.subheader("Maze")
    st.caption("Pathfinding adventure.")

st.markdown("---")
st.info("👈 Select a game from the sidebar to start playing!")
