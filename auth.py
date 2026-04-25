import streamlit as st

# ── 미리 정의된 사용자 계정 ───────────────────────────────────
USERS = {
    "summoner1": "ggwp1234",
    "traveler":  "paimon99",
    "admin":     "admin123",
    "test":      "test1234",
}

def login_page():
    st.markdown("---")
    st.markdown("### 🔐 로그인")
    st.markdown('<p style="color:#8892a4; font-size:0.85rem;">퀴즈를 시작하려면 로그인이 필요합니다.</p>', unsafe_allow_html=True)

    col1, col2 = st.columns([1, 1])
    with col1:
        username = st.text_input("아이디", placeholder="예: summoner1")
    with col2:
        password = st.text_input("비밀번호", type="password", placeholder="비밀번호 입력")

    st.markdown(
        '<p style="color:#64748b; font-size:0.78rem;">💡 테스트 계정: <code>test</code> / <code>test1234</code></p>',
        unsafe_allow_html=True
    )

    if st.button("로그인 →"):
        if username == "":
            st.error("아이디를 입력해주세요.")
        elif username not in USERS:
            st.error("존재하지 않는 아이디입니다.")
        elif USERS[username] != password:
            st.error("비밀번호가 틀렸습니다.")
        else:
            st.session_state.logged_in = True
            st.session_state.username = username
            st.success(f"환영합니다, **{username}** 님! 🎮")
            st.rerun()


def logout():
    st.session_state.logged_in = False
    st.session_state.username = ""
    st.session_state.quiz_done = False
    st.session_state.scores = {}
    st.session_state.answers = {}
    st.rerun()
