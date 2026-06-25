import streamlit as st

st.set_page_config(page_title="Maheer Universe 👑", page_icon="👑", layout="wide")

st.markdown("""
<style>
.stApp {
    background: linear-gradient(-45deg, #ff006e, #8338ec, #3a86ff, #06ffa5, #ffbe0b);
    background-size: 400% 400%;
    animation: bg 10s ease infinite;
    color: white;
}

@keyframes bg {
    0% {background-position: 0% 50%;}
    50% {background-position: 100% 50%;}
    100% {background-position: 0% 50%;}
}

.box {
    padding: 25px;
    border-radius: 20px;
    background: rgba(255,255,255,0.15);
    font-size: 25px;
    font-weight: 800;
    text-align: center;
    margin: 20px 0;
    animation: glow 2s infinite;
}

@keyframes glow {
    0% {box-shadow: 0 0 10px #ff006e;}
    50% {box-shadow: 0 0 30px #8338ec;}
    100% {box-shadow: 0 0 10px #ff006e;}
}

.title {
    text-align: center;
    font-size: 55px;
    font-weight: 900;
}

.sub {
    text-align: center;
    font-size: 20px;
}
button {
    border-radius: 15px !important;
    font-weight: 800 !important;
}
</style>
""", unsafe_allow_html=True)

if "stage" not in st.session_state:
    st.session_state.stage = 1

def show(msg):
    st.markdown(f"<div class='box'>{msg}</div>", unsafe_allow_html=True)

# ---------------- STAGE 1 ----------------
if st.session_state.stage == 1:
    st.markdown("<div class='title'>👑 MAHEER GAME 👑</div>", unsafe_allow_html=True)
    st.markdown("<div class='sub'>Choose your energy 😇😈</div>", unsafe_allow_html=True)

    c1, c2 = st.columns(2)

    if c1.button("😇 ANGEL"):
        st.session_state.msg = "JHOOOTIII 💥"
        st.session_state.stage = 2
        st.rerun()

    if c2.button("😈 DEVIL"):
        st.session_state.msg = "ARREY MAHRANI AP 👑"
        st.session_state.stage = 2
        st.rerun()

# ---------------- STAGE 2 ----------------
elif st.session_state.stage == 2:
    show(st.session_state.msg)
    st.markdown("Sigma truth: A woman is not soft or hard — she is BOTH 🔥👑")

    if st.button("NEXT"):
        st.session_state.stage = 3
        st.rerun()

# ---------------- STAGE 3 ----------------
elif st.session_state.stage == 3:
    st.markdown("<div class='title'>🥋 vs 🥊</div>", unsafe_allow_html=True)

    c1, c2 = st.columns(2)

    if c1.button("KARATE 🥋"):
        st.session_state.msg = "pata ahi tu black belt hai bakwas ni ab 🥋"
        st.session_state.stage = 4
        st.rerun()

    if c2.button("BOXING 🥊"):
        st.session_state.msg = "jo aata ni na os ko kyu choose kr rhi nalli 😂"
        st.session_state.stage = 4
        st.rerun()

# ---------------- STAGE 4 ----------------
elif st.session_state.stage == 4:
    show(st.session_state.msg)
    st.markdown("Sigma: Strength is not loud — it's consistent 💪")

    if st.button("NEXT"):
        st.session_state.stage = 5
        st.rerun()

# ---------------- STAGE 5 ----------------
elif st.session_state.stage == 5:
    st.markdown("<div class='title'>🧠 CHOOSE YOUR POWER</div>", unsafe_allow_html=True)

    c1, c2 = st.columns(2)

    if c1.button("MIND 🧠"):
        st.session_state.msg = "Smart girls don’t compete, they dominate 🔥"
        st.session_state.stage = 6
        st.rerun()

    if c2.button("VOICE 🎤"):
        st.session_state.msg = "Her voice is louder than society’s noise 💅"
        st.session_state.stage = 6
        st.rerun()

# ---------------- STAGE 6 ----------------
elif st.session_state.stage == 6:
    show(st.session_state.msg)
    st.markdown("Sigma: Feminism is not power over others — it's power over yourself 👑")

    if st.button("NEXT"):
        st.session_state.stage = 7
        st.rerun()

# ---------------- STAGE 7 ----------------
elif st.session_state.stage == 7:
    st.markdown("<div class='title'>🎨 FINAL TEST</div>", unsafe_allow_html=True)

    color = st.text_input("Enter your sister's fav colour:")

    if st.button("SUBMIT"):
        if color.lower() == "yellow":
            st.session_state.msg = "ab mil gya sukoon i generated a colourful one for u now 💛🎉"
        else:
            st.session_state.msg = "mera colour to sahi choose kr 😤"
        st.session_state.stage = 8
        st.rerun()

# ---------------- STAGE 8 ----------------
elif st.session_state.stage == 8:
    show(st.session_state.msg)

    st.markdown("""
    Sigma Final:
    A queen doesn’t need approval — she is the approval 👑🔥
    """)

    if st.button("RESTART"):
        st.session_state.stage = 1
        st.rerun()
