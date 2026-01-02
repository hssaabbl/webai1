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
selected_model = "gemini-1.5-flash"
if api_key:
    genai.configure(api_key=api_key)
    try:
        models = [m.name for m in genai.list_models() if 'generateContent' in m.supported_generation_methods]
        # 모델 이름에서 'models/' 접두사 제거 (선택 사항)
        models = [m.replace('models/', '') for m in models]
        
        # gemini-1.5-flash가 있으면 기본값으로, 없으면 첫 번째 모델 선택
        default_index = 0
        if "gemini-1.5-flash" in models:
            default_index = models.index("gemini-1.5-flash")
            
        selected_model = st.sidebar.selectbox("모델 선택", models, index=default_index)
    except Exception as e:
        st.sidebar.error(f"모델 목록을 불러오는 중 오류 발생: {e}")

# 4. 분석 함수
def get_ai_analysis(model_name, title, description):
    try:
        model = genai.GenerativeModel(model_name)
        prompt = f"다음 뉴스를 분석해줘.\n제목: {title}\n내용: {description}\n\n형식: 1. 한줄요약, 2. 핵심포인트 3가지, 3. 기사 톤"
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error: {e}"
    except Exception as e:
        return f"Error: {e}"

# 5. 메인 로직
st.title("📰 RSS 뉴스 Gemini 분석기")

if st.button("뉴스 가져오기"):
    if not api_key:
        st.warning("API 키를 입력해주세요.")
    else:
        with st.spinner("RSS 피드를 가져오는 중..."):
            feed = feedparser.parse(rss_url)
        
        if not feed.entries:
             st.error("RSS 피드를 가져올 수 없거나 비어 있습니다. URL을 확인해주세요.")
        
        for entry in feed.entries[:count]:
            with st.container():
                st.subheader(entry.title)
                st.caption(f"발행일: {entry.get('published', 'N/A')} | [원문보기]({entry.link})")
                
                with st.expander("AI 분석 결과 확인"):
                    with st.spinner("Gemini가 분석 중..."):
                        analysis = get_ai_analysis(selected_model, entry.title, entry.get('summary', ''))
                        st.markdown(analysis)
                st.markdown("---")
