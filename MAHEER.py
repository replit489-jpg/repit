import streamlit as st
st.set_page_config(page_title="Maheer's Animated World ✨", page_icon="👑", layout="wide")
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(-45deg, #ff006e, #8338ec, #3a86ff, #06ffa5) !important;
        background-size: 400% 400% !important;
        animation: gradientBG 15s ease infinite !important;
    }
    @keyframes gradientBG {
        0% { background-position: 0% 50%; }
        25% { background-position: 100% 50%; }
        50% { background-position: 50% 100%; }
        75% { background-position: 0% 0%; }
        100% { background-position: 0% 50%; }
    }
    @keyframes floatY {
        0% { transform: translateY(0px); }
        50% { transform: translateY(-15px); }
        100% { transform: translateY(0px); }
    }
    @keyframes pulseGlow {
        0% { box-shadow: 0 0 10px rgba(255,0,110,0.5); }
        50% { box-shadow: 0 0 30px rgba(255,0,110,0.9); }
        100% { box-shadow: 0 0 10px rgba(255,0,110,0.5); }
    }
    .main-title {
        font-size: 55px;
        font-weight: 900;
        text-align: center;
        color: white;
        animation: floatY 3s infinite;
    }
    .subtitle {
        text-align: center;
        color: white;
        font-size: 22px;
        margin-bottom: 30px;
    }
    .animated-box {
        font-size: 32px;
        text-align: center;
        padding: 30px;
        border-radius: 20px;
        background: rgba(255,255,255,0.15);
        animation: pulseGlow 2s infinite;
        color: white;
    }
    .stButton>button {
        font-size: 18px;
        border-radius: 15px;
        padding: 15px;
        background: linear-gradient(135deg, #ff006e, #8338ec);
        color: white;
        border: none;
    }
    .stButton>button:hover {
        transform: scale(1.05);
    }
    .divider {
        height: 4px;
        background: linear-gradient(90deg, #ff006e, #8338ec, #3a86ff, #06ffa5);
        margin: 20px 0;
    }
    </style>
""", unsafe_allow_html=True)
if "stage" not in st.session_state:
    st.session_state.stage = 1
if st.session_state.stage == 1:
    st.markdown('<p class="main-title">✨ WELCOME MAHEER ✨</p>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Choose your vibe 😇 or 😈</p>', unsafe_allow_html=True)
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        if st.button("😇 ANGEL"):
            st.session_state.reply = "💥 JHOOOTIII 💥"
            st.session_state.stage = 2
            st.rerun()
    with col2:
        if st.button("😈 DEVIL"):
            st.session_state.reply = "🔥 ARREY MAHRANI AP 🔥"
            st.session_state.stage = 2
            st.rerun()
if st.session_state.stage == 2:
    st.markdown(f'<div class="animated-box">{st.session_state.reply}</div>', unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button("🔄 Play Again"):
            st.session_state.stage = 1
            st.rerun()
