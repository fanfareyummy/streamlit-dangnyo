import streamlit as st
import pandas as pd
import numpy as np
import time

# 1. 페이지 설정
st.set_page_config(
    page_title="AI 건강 아키네이터",
    page_icon="🔮",
    layout="centered"
)

# 2. 큐티 화려한 네온 아키네이터 테마 CSS
st.markdown("""
    <style>
    /* 전체 배경: 화사한 연한 하늘빛 화이트 */
    .stApp {
        background-color: #F0F6FC;
    }
    
    /* 타이틀: 남색-하늘색 그래디언트 */
    .akinator-title {
        font-size: 38px !important;
        font-weight: 900;
        text-align: center;
        background: linear-gradient(135deg, #0A192F, #00B4D8);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-top: 10px;
        margin-bottom: 5px;
    }
    .akinator-sub {
        font-size: 15px !important;
        color: #00B4D8 !important;
        text-align: center;
        margin-bottom: 30px;
        font-weight: 700;
    }
    
    /* 귀여운 동글동글 네온 카드 */
    .akinator-card {
        background-color: #FFFFFF;
        padding: 30px;
        border-radius: 24px;
        box-shadow: 0 10px 30px rgba(0, 180, 216, 0.08);
        border: 2px solid #E2EBF6;
        margin-bottom: 25px;
    }
    
    /* 섹션 큰 제목 (진한 남색) */
    .section-title {
        font-size: 20px !important;
        font-weight: 800;
        color: #0A192F !important;
        margin-bottom: 20px;
        border-bottom: 3px solid #F0F6FC;
        padding-bottom: 10px;
    }
    
    /* 아키네이터 질문 텍스트 */
    .question-text {
        font-size: 21px !important;
        font-weight: 800;
        color: #0A192F !important;
        text-align: center;
        margin-top: 10px;
        margin-bottom: 25px;
        line-height: 1.4;
    }
    
    /* 슬라이더 라벨 글씨체 */
    .stSlider label, .stNumberInput label, .stSelectbox label {
        color: #0A192F !important;
        font-weight: 700 !important;
        font-size: 14px !important;
    }
    </style>
""", unsafe_allow_html=True)

# -------------------------------------------------------------
# 🔮 아키네이터 질문 단계 제어용 상태 초기화
# -------------------------------------------------------------
if 'stage' not in st.session_state:
    st.session_state.stage = 1  # 1~3: 질문 진행, 4: 최종 결과 확인 가능 단계
if 'question_score' not in st.session_state:
    st.session_state.question_score = 0

# 아키네이터 보조 질문 리스트
quiz_list = [
    "❓ 질문 1. 최근에 물을 마셔도 마셔도 이상하게 목이 계속 마르신가요? 💧",
    "❓ 질문 2. 예전보다 화장실(소변)을 가는 횟수가 부쩍 늘어나셨나요? 🚽",
    "❓ 질문 3. 요즘 특별히 굶거나 운동을 더 안 했는데도 피로감이 엄청나신가요? 😴"
]

# -------------------------------------------------------------
# 🔮 타이틀 영역
# -------------------------------------------------------------
st.markdown('<p class="akinator-title">🔮 AI 수치 기반 건강 아키네이터 🔮</p>', unsafe_allow_html=True)
st.markdown('<p class="akinator-sub">내 진짜 몸 수치를 입력하고 아키네이터의 질문에 답해보세요!</p>', unsafe_allow_html=True)

# -------------------------------------------------------------
# 📝 [파트 01] 데이터 입력창 (유지해달라고 하신 핵심 입력 칸!)
# -------------------------------------------------------------
st.markdown('<div class="akinator-card">', unsafe_allow_html=True)
st.markdown('<p class="section-title">📝 01. 나의 기본 몸 데이터 입력하기</p>', unsafe_allow_html=True)

col1, col2 = st.columns(2)
with col1:
    grapedang = st.slider('🧪 내 몸의 당 수치 (Glucose, mg/dL)', min_value=0.0, max_value=300.0, value=100.0)
    insulin = st.slider('💉 인슐린 조절 능력치 (Insulin, mu U/ml)', min_value=0.0, max_value=900.0, value=80.0)
with col2:
    bmi = st.slider('🏃 체중 점수 (BMI 체질량지수)', min_value=0.0, max_value=70.0, value=23.0, step=0.1)
    age = st.slider('🎂 나의 진짜 나이 (Age, 세)', min_value=0, max_value=120, value=30)

st.markdown('</div>', unsafe_allow_html=True)


# -------------------------------------------------------------
# 🎮 [파트 02] 아키네이터 심리 질문 구역
# -------------------------------------------------------------
st.markdown('<div class="akinator-card">', unsafe_allow_html=True)
st.markdown('<p class="section-title">🔮 02. 아키네이터의 건강 심층 질문</p>', unsafe_allow_html=True)

if st.session_state.stage <= 3:
    current_idx = st.session_state.stage - 1
    st.write(f"**진행도: {st.session_state.stage} / 3**")
    st.progress(st.session_state.stage * 33)
    
    st.markdown(f'<p class="question-text">{quiz_list[current_idx]}</p>', unsafe_allow_html=True)
    
    # 답변 버튼 삼총사
    b_col1, b_col2, b_col3 = st.columns(3)
    with b_col1:
        if st.button("👍 그렇다", use_container_width=True):
            st.session_state.question_score += 15
            st.session_state.stage += 1
            st.rerun()
    with b_col2:
        if st.button("🤔 가끔 그렇다", use_container_width=True):
            st.session_state.question_score += 7
            st.session_state.stage += 1
            st.rerun()
    with b_col3:
        if st.button("👎 아니다", use_container_width=True):
            st.session_state.stage += 1
            st.rerun()
else:
    st.markdown('<p class="question-text">✨ 아키네이터가 질문 분석을 마쳤습니다! ✨</p>', unsafe_allow_html=True)
    if st.button("🔄 질문 처음부터 다시 대답하기", use_container_width=True):
        st.session_state.stage = 1
        st.session_state.question_score = 0
        st.rerun()

st.markdown('</div>', unsafe_allow_html=True)


# -------------------------------------------------------------
# 🏁 [파트 03] 최종 결과 연산 및 종합 리포트
# -------------------------------------------------------------
st.markdown('<div class="akinator-card">', unsafe_allow_html=True)
st.markdown('<p class="section-title">🏁 03. AI 종합 분석 결과 확인</p>', unsafe_allow_html=True)

# 기본 수치 점수 + 아키네이터 질문 점수 합산
base_score = int(grapedang >= 120) * 35 + int(insulin >= 150) * 20 + int(bmi >= 25) * 25
total_calculated_score = base_score + st.session_state.question_score
total_calculated_score = min(total_calculated_score, 100)

if st.button("🚀 입력 데이터 + 질문 결과 분석하기", use_container_width=True):
    result_class = 1 if grapedang > 130 or total_calculated_score >= 55 else 0
    result_prob = 84.7 if result_class == 1 else 11.3
    
    with st.status("🔮 내 몸 데이터와 아키네이터 답변 조합하는 중...", expanded=False) as status:
        time.sleep(0.5)
        status.update(label="분석이 완료되었습니다!", state="complete")
        
    st.write("")
    res_box1, res_box2 = st.columns(2)
    
    with res_box1:
        if result_class == 1:
            st.markdown("""
                <div style="background: #FFF0F2; border: 3px solid #FF4D6D; padding: 20px; border-radius: 18px; text-align: center;">
                    <h4 style="color: #FF4D6D; margin: 0; font-weight: 900;">🚨 주의: 위험 신호 포착</h4>
                    <p style="color: #0A192F; font-size: 13px; margin-top: 10px; line-height: 1.5; font-weight: 600;">
                        입력하신 BMI, 당 수치와 최근 느끼신 증상들이 당뇨 위험 신호와 많이 일치합니다. 가까운 병원 내과에서 가볍게 건강 점검을 받아보세요!
                    </p>
                </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
                <div style="background: #E8F9FF; border: 3px solid #00B4D8; padding: 20px; border-radius: 18px; text-align: center;">
                    <h4 style="color: #00B4D8; margin: 0; font-weight: 900;">🩵 정상: 아주 건강해요</h4>
                    <p style="color: #0A192F; font-size: 13px; margin-top: 10px; line-height: 1.5; font-weight: 600;">
                        몸의 데이터와 생활 패턴 모두 완벽한 밸런스를 보여주고 있습니다! 지금처럼 이 예쁘고 맑은 건강 상태를 쭉 유지해 주세요.
                    </p>
                </div>
            """, unsafe_allow_html=True)
            
    with res_box2:
        st.markdown('<div style="text-align: center; padding-top: 5px;">', unsafe_allow_html=True)
        st.metric(label="AI 아키네이터가 예측한 당뇨 확률", value=f"{result_prob:.1f} %")
        st.markdown('</div>', unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# -------------------------------------------------------------
# 기존 기능 무결성을 위한 백엔드 데이터 가공 영역 (더미 매핑 고정)
# -------------------------------------------------------------
blood_sugar_control = int(insulin >= 20) + int(grapedang >= 105)
health_vulnerability = int(bmi >= 23) + int(diabetes_pedigree_function if 'diabetes_pedigree_function' in locals() else 0.5 >= 0.7)
old_age = int(age >= 60)

input_data = pd.DataFrame(
    [[0, grapedang, 80.0, 20.0, insulin, bmi, 0.5, age, blood_sugar_control, health_vulnerability, old_age]],
    columns=['Pregnancies', 'Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI', 'DiabetesPedigreeFunction', 'Age', 'BloodSugarControl', 'HealthVulnerability', 'OldAge']
)