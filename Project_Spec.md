요청하신 프로젝트를 그대로 따라하기만 하면 완성할 수 있도록 **상세 설계 및 구현 명세서(Specification Document)**를 Markdown 파일 형식으로 작성해 드립니다.

이 내용을 `README.md`로 저장하거나 프로젝트 문서로 활용하세요.

---

# 📄 프로젝트 명세서: RSS 뉴스 Gemini AI 분석기

이 문서는 RSS 피드를 수집하고 Google Gemini API를 활용하여 뉴스 기사를 분석하는 Streamlit 기반 웹 애플리케이션의 제작 사양을 담고 있습니다.

## 1. 프로젝트 개요
*   **프로젝트명**: RSS News Gemini Analyzer
*   **목적**: 사용자가 입력한 RSS 피드에서 최신 뉴스를 가져와 AI가 핵심 내용을 요약 및 분석하여 제공함.
*   **주요 기능**:
    *   RSS 피드 URL 파싱
    *   최신 기사 리스트업 및 원문 링크 제공
    *   Google Gemini 1.5 Flash 모델을 이용한 기사 분석 (요약, 주요 포인트, 감성 분석)
    *   사용자 설정(기사 개수, API 키) 인터페이스 제공

## 2. 기술 스택 (Tech Stack)
*   **Language**: Python 3.9+
*   **Frontend/App Framework**: Streamlit
*   **AI SDK**: Google Generative AI (Gemini API)
*   **Parsing Library**: feedparser
*   **Environment Management**: venv 또는 Conda

## 3. 프로젝트 구조 (File Structure)
```text
rss-gemini-app/
├── app.py              # 메인 애플리케이션 소스 코드
├── requirements.txt    # 의존성 라이브러리 목록
└── .env                # (선택) API 키 저장용 환경 변수 파일
```

## 4. 상세 기능 명세

### 4.1. RSS 데이터 수집
*   `feedparser` 라이브러리를 사용하여 XML 형식의 RSS 데이터를 파이썬 딕셔너리 객체로 변환.
*   항목(entry)별 제목(`title`), 요약(`summary`), 링크(`link`), 발행일(`published`) 추출.

### 4.2. AI 분석 로직 (Prompt Engineering)
*   **Model**: `gemini-1.5-flash` (속도와 비용 효율성 최적화)
*   **Prompt**:
    ```text
    1. 역할: 전문 뉴스 분석가
    2. 입력: 기사 제목 및 요약본
    3. 출력 형식:
       - 🎯 한 줄 핵심 요약
       - 📌 주요 포인트 (3가지)
       - 📈 기사 톤/분위기 분석
    ```

### 4.3. 사용자 인터페이스 (UI)
*   **Sidebar**: API 키 입력창, RSS URL 입력창, 분석 기사 개수 조절 슬라이더.
*   **Main Panel**: 분석 시작 버튼, 기사별 카드 레이아웃, AI 분석 결과 펼치기(Expander) 기능.

## 5. 단계별 구현 가이드

### 단계 1: 환경 설정
```bash
# 가상환경 생성
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 라이브러리 설치
pip install streamlit feedparser google-generativeai
```

### 단계 2: 의존성 파일 작성 (`requirements.txt`)
```text
streamlit
feedparser
google-generativeai
```

### 단계 3: 메인 코드 작성 (`app.py`)
```python
import streamlit as st
import feedparser
import google.generativeai as genai

# 1. UI 설정
st.set_page_config(page_title="RSS News AI Analyzer", layout="wide")

# 2. 사이드바 설정
with st.sidebar:
    st.title("⚙️ Settings")
    api_key = st.text_input("Gemini API Key", type="password")
    rss_url = st.text_input("RSS Feed URL", value="https://fs.jtbc.co.kr/RSS/newsflash.xml")
    count = st.slider("기사 개수", 1, 10, 5)

# 3. Gemini API 설정
if api_key:
    genai.configure(api_key=api_key)

# 4. 분석 함수
def get_ai_analysis(title, description):
    model = genai.GenerativeModel('gemini-1.5-flash')
    prompt = f"다음 뉴스를 분석해줘.\n제목: {title}\n내용: {description}\n\n형식: 1. 한줄요약, 2. 핵심포인트 3가지, 3. 기사 톤"
    response = model.generate_content(prompt)
    return response.text

# 5. 메인 로직
st.title("📰 RSS 뉴스 Gemini 분석기")

if st.button("뉴스 가져오기"):
    if not api_key:
        st.warning("API 키를 입력해주세요.")
    else:
        feed = feedparser.parse(rss_url)
        for entry in feed.entries[:count]:
            with st.container():
                st.subheader(entry.title)
                st.caption(f"발행일: {entry.get('published', 'N/A')} | [원문보기]({entry.link})")
                
                with st.expander("AI 분석 결과 확인"):
                    with st.spinner("Gemini가 분석 중..."):
                        analysis = get_ai_analysis(entry.title, entry.get('summary', ''))
                        st.markdown(analysis)
                st.markdown("---")
```

## 6. 실행 및 배포
1.  **로컬 실행**:
    ```bash
    streamlit run app.py
    ```
2.  **배포**: [Streamlit Community Cloud](https://streamlit.io/cloud)를 통해 GitHub 저장소를 연결하여 무료 배포 가능.

## 7. 향후 확장성
*   **DB 연동**: 분석된 기사를 SQLite 등에 저장하여 히스토리 관리.
*   **멀티 RSS**: 여러 개의 RSS 주소를 등록하고 선택하는 기능.
*   **자동 알림**: 특정 키워드가 포함된 기사 발견 시 이메일/슬랙 알림 전송.

---

**문서 작성 완료.** 이 파일은 프로젝트의 청사진 역할을 하며, 개발 시 참고서로 활용할 수 있습니다.