import streamlit as st
import json
import os

# ── 캐싱 적용: 퀴즈 데이터를 파일에서 한 번만 읽고 메모리에 유지 ──
# 퀴즈 문항은 앱 실행 중 변하지 않으므로, @st.cache_data를 사용해
# 최초 1회만 로딩하고 이후 호출에서는 캐시된 데이터를 재사용합니다.
# 이를 통해 불필요한 파일 I/O를 줄이고 응답 속도를 개선합니다.
@st.cache_data
def load_quiz_data():
    """퀴즈 JSON 파일을 읽어 반환. 캐싱으로 반복 로딩 방지."""
    print("📂 [캐시 미스] JSON 파일을 디스크에서 읽는 중...")
    base_dir = os.path.dirname(__file__)
    json_path = os.path.join(base_dir, "quiz_data.json")
    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    print("✅ [캐시 저장] 데이터 캐시에 저장 완료")
    return data["questions"]
