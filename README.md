# 🎮 게임 캐릭터 유형 판별 퀴즈

**제출자:** 2021204088 원의재

## 프로젝트 소개

LoL, 원신 등 게임을 주제로 10개의 질문에 답하면 나의 게임 캐릭터 유형(딜러/탱커/서포터/암살자)을 판별해주는 Streamlit 웹 앱입니다.

## 필수 기능

| 기능 | 설명 |
|------|------|
| 🔐 로그인 | 아이디/비밀번호 기반 로그인 (미리 정의된 계정 검증) |
| ⚡ 캐싱 | `@st.cache_data`로 퀴즈 JSON 데이터 최초 1회만 로딩 |
| 🎯 퀴즈 | 10문항 4지선다 → 점수 합산 → 4가지 유형 판별 |

## 테스트 계정

| 아이디 | 비밀번호 |
|--------|----------|
| test | test1234 |
| summoner1 | ggwp1234 |
| traveler | paimon99 |

## 실행 방법

```bash
# 1. 저장소 클론
git clone https://github.com/username/streamlit-quiz-project.git
cd streamlit-quiz-project

# 2. 가상환경 생성 및 활성화
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

# 3. 패키지 설치
pip install -r requirements.txt

# 4. 앱 실행
streamlit run app.py
```

## 파일 구조

```
streamlit_quiz/
├── app.py           # 메인 실행 파일 (페이지 설정, 라우팅)
├── auth.py          # 로그인/로그아웃 기능
├── quiz.py          # 퀴즈 화면
├── result.py        # 결과 화면
├── data.py          # 캐싱 적용 데이터 로더
├── quiz_data.json   # 퀴즈 문항 데이터
├── requirements.txt
└── .gitignore
```

## 캐싱 설명

`data.py`의 `load_quiz_data()` 함수에 `@st.cache_data`를 적용했습니다.  
퀴즈 데이터는 앱 실행 중 변하지 않으므로, 최초 1회만 파일을 읽고 이후 호출에서는 캐시된 데이터를 반환합니다.  
이를 통해 불필요한 파일 I/O를 줄이고 응답 속도를 개선합니다.
