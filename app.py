import streamlit as st
import pandas as pd
import plotly.express as px

# 1. 페이지 기본 설정 (피그마처럼 화면을 넓게 쓰기)
st.set_page_config(page_title="AI 로그 분석기", layout="wide")

# ==========================================
# 🧭 왼쪽 사이드바 (고정 메뉴판)
# ==========================================
with st.sidebar:
    st.title("AI LOG 분석기")
    
    # 두 개의 페이지를 이동할 수 있는 라디오 버튼 메뉴
    menu = st.radio("메뉴 이동", ["📊 메인 대시보드", "⚙️ 정규식 설정"])
    
    st.divider() # 연한 회색 가로선
    
    # '메인 대시보드' 화면일 때만 파일 업로드와 AI 분석 버튼 표시
    if menu == "📊 메인 대시보드":
        st.file_uploader("로그 파일 업로드 (.log)")
        # 피그마의 핑크색 버튼 느낌을 위해 type="primary" 사용
        st.button("AI 분석 시작", type="primary", use_container_width=True)

# ==========================================
# 🖥️ 화면 1: 메인 대시보드
# ==========================================
if menu == "📊 메인 대시보드":
    st.subheader("🤖 LLM 기반 이상 원인 분석")
    st.info("분석 결과: 14:32:10경 발생한 에러는 데이터베이스 연결 시간 초과(Timeout)로 판단됩니다.")
    
    st.write("---")
    
    # 중간 화면: 그래프 2개 나란히 배치 (7:3 비율, 피그마와 동일)
    col1, col2 = st.columns([7, 3])
    
    with col1:
        st.write("### 📈 시간대별 ERROR/WARN 추이")
        # 꺾은선 그래프 가짜 데이터
        df_line = pd.DataFrame({'시간': ['14:30', '14:31', '14:32', '14:33', '14:34'], '에러건수': [1, 2, 8, 3, 1]})
        fig_line = px.line(df_line, x='시간', y='에러건수', markers=True)
        st.plotly_chart(fig_line, use_container_width=True)
        
    with col2:
        st.write("### 🍩 로그 레벨 비율")
        # 파이차트 가짜 데이터 (ERROR는 빨간색으로 시각화)
        df_pie = pd.DataFrame({'레벨': ['INFO', 'WARN', 'ERROR'], '비율': [80, 15, 5]})
        fig_pie = px.pie(df_pie, values='비율', names='레벨', color='레벨',
                         color_discrete_map={'ERROR':'#ff4b4b', 'WARN':'#ffa421', 'INFO':'#0068c9'})
        st.plotly_chart(fig_pie, use_container_width=True)
        
    # 하단 화면: 타임라인 표
    st.write("### 📝 이상 탐지 로그 타임라인")
    log_data = pd.DataFrame({
        "Date": ["2026-03-29", "2026-03-29"],
        "Time": ["14:32:10", "14:31:05"],
        "Level": ["ERROR", "INFO"],
        "Msg": ["Database connection failed from IP 192.168.0.1", "User login success"]
    })
    st.dataframe(log_data, use_container_width=True)

# ==========================================
# 🖥️ 화면 2: 정규식 설정 페이지
# ==========================================
elif menu == "⚙️ 정규식 설정":
    st.subheader("⚙️ 정규식(Regex) 패턴 설정")
    
    # 1층: 샘플 로그 입력창
    st.write("**1. 샘플 로그 입력**")
    st.text_input("샘플 로그", value="2026-03-29 14:32:10 [ERROR] Database connection failed from IP 192.168.0.1", label_visibility="collapsed")
    
    st.write("") # 빈칸 띄우기
    
    # 2층: 정규식 작성창
    st.write("**2. 정규식 패턴 설계**")
    st.text_input("정규식", value="(?P<date>\d{4}-\d{2}-\d{2}) (?P<time>\d{2}:\d{2}:\d{2}) \[(?P<level>[A-Z]+)\] (?P<msg>.*)", label_visibility="collapsed")
    
    st.write("") 
    
    # 3층: 결과 미리보기 표
    st.write("**3. 추출 결과 미리보기**")
    preview_data = pd.DataFrame({
        "Date": ["2026-03-29"],
        "Time": ["14:32:10"],
        "Level": ["ERROR"],
        "Msg": ["Database connection failed from IP 192.168.0.1"]
    })
    st.dataframe(preview_data, use_container_width=True)
    
    # 오른쪽 하단에 파란색 버튼 배치 (빈 공간을 이용해 우측 정렬)
    st.write("")
    col_blank1, col_blank2, col_btn = st.columns([6, 2, 2]) 
    with col_btn:
        if st.button("설정 저장 및 대시보드 적용", type="primary", use_container_width=True):
            st.success("✅ 정규식이 저장되었습니다!")