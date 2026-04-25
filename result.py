import streamlit as st
from auth import logout

RESULTS = {
    "딜러": {
        "emoji": "⚔️",
        "title": "딜러형 — 이즈리얼 / 방랑자",
        "color": "#ff6b35",
        "description": (
            "당신은 게임의 핵심 화력! 목표를 정하면 끝까지 밀어붙이는 추진력과 "
            "강력한 공격 본능을 가지고 있습니다. LoL의 이즈리얼처럼 화려한 스킬샷으로 "
            "적을 처치하거나, 원신의 방랑자처럼 하늘에서 적을 쓸어버리는 스타일이죠. "
            "팀의 주포 역할을 즐기며 화력으로 판을 주도하는 것을 즐깁니다."
        ),
        "strengths": ["🎯 높은 집중력과 목표 지향성", "💥 공격적이고 주도적인 성향", "⚡ 빠른 판단과 실행력"],
        "weaknesses": ["🤝 팀 협력보다 개인 플레이 선호", "🛡️ 생존력이 약해 리스크 높음"],
        "similar": ["이즈리얼 (LoL)", "징크스 (LoL)", "방랑자 (원신)", "클레 (원신)"],
    },
    "탱커": {
        "emoji": "🛡️",
        "title": "탱커형 — 말파이트 / 중운",
        "color": "#00d4ff",
        "description": (
            "당신은 팀의 든든한 방패! 묵묵히 앞에서 모든 것을 받아내며 "
            "아군이 안심하고 싸울 수 있는 환경을 만들어줍니다. LoL의 말파이트처럼 "
            "적진에 뛰어들어 CC로 판을 열거나, 원신의 중운처럼 지켜야 할 것을 끝까지 "
            "지키는 강인한 캐릭터입니다. 책임감이 강하고 신뢰받는 존재입니다."
        ),
        "strengths": ["🛡️ 강한 책임감과 인내심", "🤝 팀을 위해 희생할 줄 아는 리더십", "😌 안정적이고 믿음직스러운 성격"],
        "weaknesses": ["💥 단독 활약 시 화력 부족", "⚡ 느린 템포에 대응하기 어려움"],
        "similar": ["말파이트 (LoL)", "레오나 (LoL)", "중운 (원신)", "노엘 (원신)"],
    },
    "서포터": {
        "emoji": "💚",
        "title": "서포터형 — 룰루 / 바이퍼",
        "color": "#22c55e",
        "description": (
            "당신은 팀의 심장! 아군을 살리고 강화하며 팀 전체를 빛나게 하는 숨은 영웅입니다. "
            "LoL의 룰루처럼 아군을 강화하고 적을 방해하거나, 원신의 바이퍼처럼 "
            "파티를 힐하고 버프를 넣어 모두를 최강으로 만드는 스타일이죠. "
            "타인에 대한 배려심이 깊고 공감 능력이 뛰어납니다."
        ),
        "strengths": ["🤗 높은 공감 능력과 배려심", "🌟 팀 시너지를 극대화하는 조율 능력", "💊 위기 상황에서 침착한 대응"],
        "weaknesses": ["💥 단독 처리 능력 부족", "😢 아군 의존도가 높아 고독한 상황에 약함"],
        "similar": ["룰루 (LoL)", "소나 (LoL)", "바이퍼 (원신)", "코코미 (원신)"],
    },
    "암살자": {
        "emoji": "🗡️",
        "title": "암살자형 — 제드 / 후토우",
        "color": "#a855f7",
        "description": (
            "당신은 그림자 속의 칼날! 조용히 때를 기다리다 결정적 순간에 모든 것을 "
            "뒤집는 반전의 달인입니다. LoL의 제드처럼 그림자를 이용해 적 핵심을 "
            "순식간에 제거하거나, 원신의 후토우처럼 순간 폭딜로 적을 붕괴시키는 스타일이죠. "
            "냉철한 판단력과 타이밍 감각이 탁월합니다."
        ),
        "strengths": ["⚡ 뛰어난 순간 판단력과 타이밍 감각", "😎 냉철하고 분석적인 사고", "🎭 상황 반전 능력"],
        "weaknesses": ["🛡️ 지속전에서 취약한 생존력", "🤝 팀 전체 기여보다 개인 임팩트에 집중"],
        "similar": ["제드 (LoL)", "아칼리 (LoL)", "후토우 (원신)", "카에데하라 카즈하 (원신)"],
    },
}

def result_page():
    scores = st.session_state.scores
    result_type = max(scores, key=scores.get)
    info = RESULTS[result_type]

    st.markdown("---")
    st.markdown(
        f'<div style="text-align:center; font-size:4rem; margin-bottom:0.5rem;">{info["emoji"]}</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        f'<div style="text-align:center; font-size:1.6rem; font-weight:900; '
        f'color:{info["color"]}; margin-bottom:0.5rem;">{info["title"]}</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        f'<div style="text-align:center; color:#8892a4; font-size:0.85rem; margin-bottom:1.5rem;">'
        f'{st.session_state.username} 님의 게임 캐릭터 유형</div>',
        unsafe_allow_html=True
    )

    # 설명
    st.markdown(
        f'<div style="background:rgba(255,255,255,0.04); border-left:4px solid {info["color"]}; '
        f'border-radius:8px; padding:16px 20px; color:#cbd5e0; line-height:1.8; margin-bottom:1.5rem;">'
        f'{info["description"]}</div>',
        unsafe_allow_html=True
    )

    # 점수 그래프
    st.markdown("#### 📊 유형별 점수")
    max_score = max(scores.values()) if max(scores.values()) > 0 else 1
    type_colors = {"딜러": "#ff6b35", "탱커": "#00d4ff", "서포터": "#22c55e", "암살자": "#a855f7"}
    type_emojis = {"딜러": "⚔️", "탱커": "🛡️", "서포터": "💚", "암살자": "🗡️"}

    for t, s in sorted(scores.items(), key=lambda x: -x[1]):
        pct = int(s / max_score * 100)
        st.markdown(
            f'<div style="margin-bottom:10px;">'
            f'<div style="display:flex; justify-content:space-between; margin-bottom:4px;">'
            f'<span style="color:#e2e8f0;">{type_emojis[t]} {t}</span>'
            f'<span style="color:{type_colors[t]}; font-weight:700;">{s}점</span>'
            f'</div>'
            f'<div style="background:rgba(255,255,255,0.08); border-radius:999px; height:10px;">'
            f'<div style="width:{pct}%; background:{type_colors[t]}; border-radius:999px; height:10px; '
            f'transition:width 0.5s;"></div>'
            f'</div></div>',
            unsafe_allow_html=True
        )

    # 강점/약점
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**✅ 강점**")
        for s in info["strengths"]:
            st.markdown(f'<div style="color:#a0e9a0; font-size:0.88rem; margin-bottom:4px;">{s}</div>', unsafe_allow_html=True)
    with col2:
        st.markdown("**⚠️ 약점**")
        for w in info["weaknesses"]:
            st.markdown(f'<div style="color:#fca5a5; font-size:0.88rem; margin-bottom:4px;">{w}</div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # 유사 캐릭터
    st.markdown("#### 🎮 당신과 닮은 캐릭터")
    cols = st.columns(len(info["similar"]))
    for col, char in zip(cols, info["similar"]):
        col.markdown(
            f'<div style="text-align:center; background:rgba(255,255,255,0.05); '
            f'border:1px solid {info["color"]}44; border-radius:10px; padding:10px 6px; '
            f'font-size:0.8rem; color:#e2e8f0;">{char}</div>',
            unsafe_allow_html=True
        )

    st.markdown("<br>", unsafe_allow_html=True)
    col_retry, col_logout = st.columns(2)
    with col_retry:
        if st.button("🔄 다시 풀기"):
            st.session_state.quiz_done = False
            st.session_state.scores = {}
            st.session_state.answers = {}
            # 퀴즈 라디오 초기화
            for i in range(10):
                if f"q_{i}" in st.session_state:
                    del st.session_state[f"q_{i}"]
            st.rerun()
    with col_logout:
        if st.button("🚪 로그아웃"):
            logout()
