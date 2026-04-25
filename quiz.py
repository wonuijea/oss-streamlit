import streamlit as st
from data import load_quiz_data
from auth import logout

def quiz_page():
    questions = load_quiz_data()

    # ── 상단 바 ────────────────────────────────────────────────
    col_user, col_logout = st.columns([3, 1])
    with col_user:
        st.markdown(
            f'<p style="color:#00d4ff; font-weight:700; margin:0;">⚔️ {st.session_state.username} 님의 전장</p>',
            unsafe_allow_html=True
        )
    with col_logout:
        if st.button("로그아웃"):
            logout()

    st.markdown("---")
    st.markdown("### 📋 유형 판별 퀴즈")
    st.markdown(
        '<p style="color:#8892a4; font-size:0.88rem;">10개의 질문에 답하면 당신의 게임 캐릭터 유형을 알려드립니다!</p>',
        unsafe_allow_html=True
    )

    # 유형 설명
    with st.expander("🗺️ 4가지 유형 미리보기"):
        cols = st.columns(4)
        types = [
            ("⚔️ 딜러", "화력으로 승부!", "#ff6b35"),
            ("🛡️ 탱커", "팀의 방패!", "#00d4ff"),
            ("💚 서포터", "팀을 살리는 힘!", "#22c55e"),
            ("🗡️ 암살자", "순간의 일격!", "#a855f7"),
        ]
        for col, (name, desc, color) in zip(cols, types):
            col.markdown(
                f'<div style="text-align:center; padding:8px; border:1px solid {color}44; border-radius:8px;">'
                f'<div style="font-size:1.4rem;">{name.split()[0]}</div>'
                f'<div style="color:{color}; font-weight:700; font-size:0.85rem;">{name.split()[1]}</div>'
                f'<div style="color:#8892a4; font-size:0.75rem;">{desc}</div>'
                f'</div>',
                unsafe_allow_html=True
            )

    st.markdown("<br>", unsafe_allow_html=True)

    # ── 퀴즈 문항 ─────────────────────────────────────────────
    answers = {}
    all_answered = True

    for i, q in enumerate(questions):
        st.markdown(
            f'<div style="background:rgba(255,255,255,0.03); border-left:3px solid #a855f7; '
            f'border-radius:8px; padding:12px 16px; margin-bottom:0.5rem;">'
            f'<span style="color:#a855f7; font-weight:700; font-size:0.8rem;">Q{i+1}</span>'
            f'<span style="color:#e2e8f0; font-weight:600; margin-left:8px;">{q["question"]}</span>'
            f'</div>',
            unsafe_allow_html=True
        )

        option_labels = [opt["text"] for opt in q["options"]]
        choice = st.radio(
            label=f"q{i+1}",
            options=option_labels,
            index=None,
            label_visibility="collapsed",
            key=f"q_{i}"
        )

        if choice is None:
            all_answered = False
        else:
            # 선택한 보기의 점수 딕셔너리 저장
            for opt in q["options"]:
                if opt["text"] == choice:
                    answers[i] = opt["scores"]
                    break

        st.markdown("<br>", unsafe_allow_html=True)

    # 진행률 표시
    answered_count = sum(1 for i in range(len(questions)) if st.session_state.get(f"q_{i}") is not None)
    st.progress(answered_count / len(questions), text=f"{answered_count}/{len(questions)} 완료")

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button("🎯 결과 확인하기"):
        if not all_answered:
            st.warning("⚠️ 모든 질문에 답해주세요!")
        else:
            # 유형별 점수 합산
            total = {"딜러": 0, "탱커": 0, "서포터": 0, "암살자": 0}
            for score_dict in answers.values():
                for k, v in score_dict.items():
                    total[k] += v
            st.session_state.scores = total
            st.session_state.answers = answers
            st.session_state.quiz_done = True
            st.rerun()
