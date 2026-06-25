import streamlit as st
st.set_page_config(page_title="Maheer's World 👑", page_icon="👑", layout="wide")
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;700;900&display=swap');
    .stApp {
        background: linear-gradient(-45deg, #ff006e, #8338ec, #3a86ff, #06ffa5, #ffbe0b) !important;
        background-size: 400% 400% !important;
        animation: gradientBG 12s ease infinite !important;
        font-family: 'Poppins', sans-serif !important;
    }
    @keyframes gradientBG {
        0%   { background-position: 0% 50%; }
        25%  { background-position: 100% 50%; }
        50%  { background-position: 50% 100%; }
        75%  { background-position: 0% 0%; }
        100% { background-position: 0% 50%; }
    }
    @keyframes floatY {
        0%   { transform: translateY(0px) rotate(-1deg); }
        50%  { transform: translateY(-18px) rotate(1deg); }
        100% { transform: translateY(0px) rotate(-1deg); }
    }
    @keyframes pulseGlow {
        0%   { box-shadow: 0 0 15px rgba(255,0,110,0.6); }
        50%  { box-shadow: 0 0 45px rgba(131,56,236,0.9), 0 0 80px rgba(58,134,255,0.5); }
        100% { box-shadow: 0 0 15px rgba(255,0,110,0.6); }
    }
    @keyframes slideIn {
        0%   { opacity: 0; transform: translateY(40px); }
        100% { opacity: 1; transform: translateY(0px); }
    }
    .main-title {
        font-size: 62px;
        font-weight: 900;
        text-align: center;
        color: white;
        text-shadow: 3px 3px 0px rgba(0,0,0,0.2);
        animation: floatY 3s ease-in-out infinite;
        margin-bottom: 5px;
    }
    .subtitle {
        text-align: center;
        color: white;
        font-size: 20px;
        margin-bottom: 25px;
        animation: slideIn 0.8s ease forwards;
        font-weight: 600;
    }
    .response-box {
        font-size: 30px;
        font-weight: 800;
        text-align: center;
        padding: 35px;
        border-radius: 25px;
        background: rgba(255,255,255,0.15);
        backdrop-filter: blur(10px);
        animation: pulseGlow 2s infinite;
        color: white;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        margin: 20px 0;
    }
    .sigma-msg {
        font-size: 18px;
        font-weight: 600;
        text-align: center;
        padding: 18px 30px;
        border-radius: 20px;
        background: rgba(255,255,255,0.2);
        backdrop-filter: blur(8px);
        color: white;
        margin: 10px 0 25px 0;
        animation: slideIn 1s ease forwards;
        font-style: italic;
        border-left: 5px solid #ffbe0b;
    }
    .stage-badge {
        text-align: center;
        color: rgba(255,255,255,0.85);
        font-size: 14px;
        font-weight: 700;
        letter-spacing: 3px;
        text-transform: uppercase;
        margin-bottom: 8px;
    }
    .divider {
        height: 4px;
        background: linear-gradient(90deg, #ff006e, #ffbe0b, #8338ec, #06ffa5, #3a86ff);
        border-radius: 10px;
        margin: 18px 0;
    }
    .stButton > button {
        font-size: 20px;
        font-weight: 800;
        border-radius: 18px;
        padding: 18px 10px;
        width: 100%;
        color: white;
        border: none;
        cursor: pointer;
        transition: all 0.3s ease;
        text-shadow: 1px 1px 3px rgba(0,0,0,0.3);
        box-shadow: 0 8px 20px rgba(0,0,0,0.2);
    }
    .stButton > button:hover {
        transform: scale(1.07) translateY(-3px);
        box-shadow: 0 15px 30px rgba(0,0,0,0.3);
    }
    div[data-testid="column"]:nth-child(1) .stButton > button {
        background: linear-gradient(135deg, #ff006e, #ff4d9e);
    }
    div[data-testid="column"]:nth-child(2) .stButton > button {
        background: linear-gradient(135deg, #8338ec, #a06af0);
    }
    div[data-testid="column"]:nth-child(3) .stButton > button {
        background: linear-gradient(135deg, #3a86ff, #66a3ff);
    }
    .stTextInput > div > div > input {
        border-radius: 15px;
        border: 3px solid rgba(255,255,255,0.5);
        background: rgba(255,255,255,0.2);
        color: white;
        font-size: 18px;
        font-weight: 700;
        padding: 12px 20px;
    }
    .stTextInput > div > div > input::placeholder {
        color: rgba(255,255,255,0.6);
    }
    label { color: white !important; font-weight: 700 !important; font-size: 18px !important; }
    .progress-bar-outer {
        background: rgba(255,255,255,0.2);
        border-radius: 20px;
        height: 14px;
        margin: 10px 0 25px 0;
        overflow: hidden;
    }
    .progress-bar-inner {
        height: 100%;
        border-radius: 20px;
        background: linear-gradient(90deg, #ffbe0b, #ff006e, #8338ec);
        transition: width 0.5s ease;
    }
    </style>
""", unsafe_allow_html=True)
if "stage" not in st.session_state:
    st.session_state.stage = 0
if "history" not in st.session_state:
    st.session_state.history = []
TOTAL_STAGES = 7
def progress_bar(stage):
    pct = int((stage / TOTAL_STAGES) * 100)
    st.markdown(f"""
        <div class="stage-badge">Stage {stage} of {TOTAL_STAGES}</div>
        <div class="progress-bar-outer">
            <div class="progress-bar-inner" style="width:{pct}%"></div>
        </div>
    """, unsafe_allow_html=True)
def show_response(response, sigma):
    st.markdown(f'<div class="response-box">{response}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="sigma-msg">💬 {sigma}</div>', unsafe_allow_html=True)
def divider():
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
def next_btn():
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button("➡️ Continue"):
            st.session_state.stage += 1
            st.rerun()
def restart_btn():
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button("🔄 Play Again from Start"):
            st.session_state.stage = 0
            st.session_state.history = []
            st.rerun()
# STAGE 0: WELCOME
if st.session_state.stage == 0:
    st.markdown('<p class="main-title">👑 WELCOME MAHEER 👑</p>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">This world was built just for you, queen 🌸</p>', unsafe_allow_html=True)
    divider()
    st.markdown('<p class="subtitle">You are about to go on a journey... choose wisely 😌</p>', unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("✨ START MY JOURNEY ✨"):
            st.session_state.stage = 1
            st.rerun()
# STAGE 1: ANGEL OR DEVIL
elif st.session_state.stage == 1:
    progress_bar(1)
    st.markdown('<p class="main-title">😇 or 😈 ?</p>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Choose your vibe, Maheer...</p>', unsafe_allow_html=True)
    divider()
    col1, col2 = st.columns(2)
    with col1:
        if st.button("😇 ANGEL"):
            st.session_state.history.append(("angel", "JHOOOTIII 💥", "Every angel has a little devil inside — and that's what makes her dangerous 😇🔥"))
            st.session_state.stage = 1.5
            st.rerun()
    with col2:
        if st.button("😈 DEVIL"):
            st.session_state.history.append(("devil", "ARREY MAHRANI AP 🔥", "A woman who owns her power is the most terrifying thing to a weak man 😈👑"))
            st.session_state.stage = 1.5
            st.rerun()
elif st.session_state.stage == 1.5:
    progress_bar(1)
    r, msg, sigma = st.session_state.history[-1]
    show_response(msg, sigma)
    next_btn()
# STAGE 2: KARATE OR BOXING
elif st.session_state.stage == 2:
    progress_bar(2)
    st.markdown('<p class="main-title">🥋 or 🥊 ?</p>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Pick your fighting style, warrior 💪</p>', unsafe_allow_html=True)
    divider()
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🥋 KARATE"):
            st.session_state.history.append(("karate", "pata ahi tu black belt hai bakwas ni ab 🥋", "She doesn't need a knight — she IS the warrior 🔥👊"))
            st.session_state.stage = 2.5
            st.rerun()
    with col2:
        if st.button("🥊 BOXING"):
            st.session_state.history.append(("boxing", "jo aata ni na os ko kyu choose kr rhi nalli 🥊😭", "Stay in your lane queen, or at least LEARN the lane first 😂👑"))
            st.session_state.stage = 2.5
            st.rerun()
elif st.session_state.stage == 2.5:
    progress_bar(2)
    r, msg, sigma = st.session_state.history[-1]
    show_response(msg, sigma)
    next_btn()
# STAGE 3: SUPERPOWER
elif st.session_state.stage == 3:
    progress_bar(3)
    st.markdown('<p class="main-title">✨ Pick Your Superpower ✨</p>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">If you could have one power, what would it be?</p>', unsafe_allow_html=True)
    divider()
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🫥 INVISIBILITY"):
            st.session_state.history.append(("invisible", "Sahi choice! Invisible ho jao aur log kya bolte hai suno 👂🫥", "The quietest people hear the loudest truths 🤫✨"))
            st.session_state.stage = 3.5
            st.rerun()
    with col2:
        if st.button("🧠 MIND CONTROL"):
            st.session_state.history.append(("mindcontrol", "HAAYE already itna control hai — aur chahiye? 😭🧠", "A woman with a sharp mind is already the most powerful force in the room 🔥👑"))
            st.session_state.stage = 3.5
            st.rerun()
elif st.session_state.stage == 3.5:
    progress_bar(3)
    r, msg, sigma = st.session_state.history[-1]
    show_response(msg, sigma)
    next_btn()
# STAGE 4: QUEEN OR BOSS
elif st.session_state.stage == 4:
    progress_bar(4)
    st.markdown('<p class="main-title">👸 or 💼 ?</p>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">What is your true title, Maheer?</p>', unsafe_allow_html=True)
    divider()
    col1, col2 = st.columns(2)
    with col1:
        if st.button("👸 QUEEN"):
            st.session_state.history.append(("queen", "Haan bilkul — takhht tera, taaj tera, sab tera 👸✨", "Queens don't compete — they reign 👑💅"))
            st.session_state.stage = 4.5
            st.rerun()
    with col2:
        if st.button("💼 BOSS"):
            st.session_state.history.append(("boss", "BOSS LADY energy detected — room enter karo toh silence ho ✨💼", "She's not a boss babe — she's THE boss, period. 💼🔥"))
            st.session_state.stage = 4.5
            st.rerun()
elif st.session_state.stage == 4.5:
    progress_bar(4)
    r, msg, sigma = st.session_state.history[-1]
    show_response(msg, sigma)
    next_btn()
# STAGE 5: VIBE
elif st.session_state.stage == 5:
    progress_bar(5)
    st.markdown('<p class="main-title">🐺 What is Your Vibe? 🌸</p>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Be honest with yourself 💫</p>', unsafe_allow_html=True)
    divider()
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🌸 SOFT BUT DEADLY"):
            st.session_state.history.append(("soft", "Flowers have thorns for a reason 🌸🗡️ — you are THAT", "She smiles like sunshine and hits like lightning ⚡🌸"))
            st.session_state.stage = 5.5
            st.rerun()
    with col2:
        if st.button("🔥 LOUD AND PROUD"):
            st.session_state.history.append(("loud", "YESSS QUEEN! Your voice shakes rooms 🔥🎤", "She doesn't lower her voice — she raises the bar 📢💪"))
            st.session_state.stage = 5.5
            st.rerun()
elif st.session_state.stage == 5.5:
    progress_bar(5)
    r, msg, sigma = st.session_state.history[-1]
    show_response(msg, sigma)
    next_btn()
# STAGE 6: WEAPON
elif st.session_state.stage == 6:
    progress_bar(6)
    st.markdown('<p class="main-title">⚔️ Your Weapon of Choice ⚔️</p>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Every queen has her secret weapon 👀</p>', unsafe_allow_html=True)
    divider()
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("🧠 BRAIN"):
            st.session_state.history.append(("brain", "YAAR TU TOH GENIUS HAI 🧠✨ Dunya jalegi teri intelligence se", "The sharpest weapon a woman carries is her mind 🔪🧠"))
            st.session_state.stage = 6.5
            st.rerun()
    with col2:
        if st.button("💬 WORDS"):
            st.session_state.history.append(("words", "Teri zaban se hi teer chalte hain 💬🎯 — log sambhal ke rahein", "She didn't need an army — one sentence from her was enough 🗡️💬"))
            st.session_state.stage = 6.5
            st.rerun()
    with col3:
        if st.button("👁️ THE STARE"):
            st.session_state.history.append(("stare", "Woh wala look 👁️ — banda seedha ho jaata hai instantly 💀", "Her silence is louder than anyone else's screams 👁️🤫"))
            st.session_state.stage = 6.5
            st.rerun()
elif st.session_state.stage == 6.5:
    progress_bar(6)
    r, msg, sigma = st.session_state.history[-1]
    show_response(msg, sigma)
    next_btn()
# STAGE 7: FAVOURITE COLOUR
elif st.session_state.stage == 7:
    progress_bar(7)
    st.markdown('<p class="main-title">🎨 Final Question, Queen 🎨</p>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Enter your favourite colour below ⬇️</p>', unsafe_allow_html=True)
    divider()
    colour = st.text_input("Type your favourite colour:", placeholder="e.g. yellow, pink, blue...")
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button("✅ SUBMIT"):
            if colour.strip().lower() == "yellow":
                st.session_state.history.append(("yellow", "Ab mil gya sukoon 💛✨ I generated a colourful one for u now!", "Yellow is the colour of sunshine, joy, and queens who glow without trying ☀️👑"))
            else:
                st.session_state.history.append(("wrong", f"'{colour}'?? Mera colour to sahi choose kr nalli 😤🎨", "Even her wrong answer is iconic — that's Maheer for you 💅"))
            st.session_state.stage = 7.5
            st.rerun()
elif st.session_state.stage == 7.5:
    progress_bar(7)
    r, msg, sigma = st.session_state.history[-1]
    show_response(msg, sigma)
    divider()
    st.markdown('<p class="main-title">🎉 JOURNEY COMPLETE, QUEEN! 🎉</p>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">You survived all 7 stages — absolutely iconic 👑✨</p>', unsafe_allow_html=True)
    st.markdown('<div class="sigma-msg">💫 "A woman who knows her worth doesn\'t negotiate with those who don\'t — she simply moves on and lets them watch." — MAHEER\'S CODE OF LIFE 💫</div>', unsafe_allow_html=True)
    restart_btn()
if isinstance(st.session_state.stage, float) and st.session_state.stage == int(st.session_state.stage) + 0.5:
    pass
elif isinstance(st.session_state.stage, float):
    st.session_state.stage = int(st.session_state.stage) + 1
    st.rerun()
