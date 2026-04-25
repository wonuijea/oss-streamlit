import streamlit as st
from auth import login_page, logout
from quiz import quiz_page
from result import result_page

st.set_page_config(
    page_title="게임 유형 판별 퀴즈",
    page_icon="🎮",
    layout="centered",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Noto+Sans+KR:wght@300;400;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Noto Sans KR', sans-serif;
}

.stApp {
    background: linear-gradient(135deg, #0d0d1a 0%, #1a0a2e 50%, #0a1628 100%);
    min-height: 100vh;
}

.game-title {
    font-family: 'Orbitron', monospace;
    font-size: 2.2rem;
    font-weight: 900;
    background: linear-gradient(90deg, #00d4ff, #a855f7, #ff6b35);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    text-align: center;
    letter-spacing: 2px;
    margin-bottom: 0.2rem;
}

.subtitle {
    text-align: center;
    color: #8892a4;
    font-size: 0.9rem;
    letter-spacing: 1px;
    margin-bottom: 2rem;
}

.student-badge {
    background: linear-gradient(135deg, rgba(0,212,255,0.1), rgba(168,85,247,0.1));
    border: 1px solid rgba(0,212,255,0.3);
    border-radius: 12px;
    padding: 14px 24px;
    text-align: center;
    margin-bottom: 2rem;
    backdrop-filter: blur(10px);
}
.student-badge .label {
    font-size: 0.75rem;
    color: #00d4ff;
    letter-spacing: 2px;
    font-weight: 700;
    text-transform: uppercase;
}
.student-badge .info {
    font-size: 1.1rem;
    color: #e2e8f0;
    font-weight: 700;
    margin-top: 4px;
}

.card {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 16px;
    padding: 2rem;
    backdrop-filter: blur(20px);
}

.stButton > button {
    background: linear-gradient(135deg, #00d4ff, #a855f7) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    font-family: 'Noto Sans KR', sans-serif !important;
    font-weight: 700 !important;
    font-size: 1rem !important;
    padding: 0.6rem 2rem !important;
    transition: all 0.3s ease !important;
    width: 100% !important;
}
.stButton > button:hover {
    opacity: 0.85 !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 24px rgba(0,212,255,0.3) !important;
}

/* 입력창 */
.stTextInput > div > div > input {
    background: rgba(30, 30, 60, 0.9) !important;
    border: 1px solid rgba(0,212,255,0.4) !important;
    border-radius: 10px !important;
    color: #ffffff !important;
    font-family: 'Noto Sans KR', sans-serif !important;
    caret-color: #00d4ff !important;
}
.stTextInput > div > div > input::placeholder {
    color: #6b7a99 !important;
}
.stTextInput > div > div > input:focus {
    border-color: #00d4ff !important;
    box-shadow: 0 0 0 2px rgba(0,212,255,0.2) !important;
}
.stTextInput label {
    color: #a0aec0 !important;
    font-weight: 600 !important;
}

/* Radio 버튼 - 글씨 흰색 강제 */
.stRadio > div { gap: 0.5rem; }

.stRadio label,
div[data-testid="stRadio"] label {
    color: #e2e8f0 !important;
    background: rgba(255,255,255,0.06) !important;
    border: 1px solid rgba(255,255,255,0.12) !important;
    border-radius: 8px !important;
    padding: 8px 12px !important;
    width: 100% !important;
    transition: all 0.2s !important;
}
.stRadio label:hover,
div[data-testid="stRadio"] label:hover {
    background: rgba(168,85,247,0.15) !important;
    border-color: rgba(168,85,247,0.5) !important;
}

/* 라디오 내부 모든 텍스트 요소 흰색 */
.stRadio label *,
div[data-testid="stRadio"] label *,
div[data-testid="stRadio"] p,
div[data-testid="stRadio"] span {
    color: #e2e8f0 !important;
}

hr {
    border-color: rgba(255,255,255,0.08) !important;
}
.stAlert {
    border-radius: 10px !important;
}
.stProgress > div > div {
    background: linear-gradient(90deg, #00d4ff, #a855f7) !important;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="game-title">🎮 GAME TYPE QUIZ</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">당신은 어떤 게임 캐릭터 유형인가요?</div>', unsafe_allow_html=True)

st.markdown("""
<div class="student-badge">
    <div class="label">제출자 정보</div>
    <div class="info">2021204088 &nbsp;|&nbsp; 원의재</div>
</div>
""", unsafe_allow_html=True)

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "username" not in st.session_state:
    st.session_state.username = ""
if "quiz_done" not in st.session_state:
    st.session_state.quiz_done = False
if "scores" not in st.session_state:
    st.session_state.scores = {}
if "answers" not in st.session_state:
    st.session_state.answers = {}

if not st.session_state.logged_in:
    login_page()
elif st.session_state.quiz_done:
    result_page()
else:
    quiz_page()
