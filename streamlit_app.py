import random

import streamlit as st
from openai import OpenAI
import json

# 페이지 설정
st.set_page_config(
    page_title="AI MBTI 성격 테스트",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 커스텀 CSS - 최신 트렌드 디자인
st.markdown("""
<style>
    /* 전체 배경 그라데이션 */
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    
    /* Streamlit 기본 요소 숨기기 */
    header {
        visibility: hidden;
    }
    
    #MainMenu {
        visibility: hidden;
    }
    
    footer {
        visibility: hidden;
    }
    
    .stDeployButton {
        visibility: hidden;
    }
    
    /* 빈 컨테이너 숨기기 */
    .element-container:has(> .stMarkdown > div:empty) {
        display: none;
    }
    
    /* Streamlit 기본 여백 제거 */
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1000px;
    }
    
    /* 빈 div 숨기기 */
    div:empty {
        display: none;
    }
    
    /* 메인 컨테이너 */
    .main-container {
        background: #ffffff;
        border-radius: 24px;
        padding: 3rem;
        box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
        margin: 2rem auto;
        max-width: 900px;
    }
    
    /* 제목 스타일 */
    .title {
        font-size: 3rem;
        font-weight: 800;
        color: #1a202c;
        text-align: center;
        margin-bottom: 1rem;
        padding: 0.5rem;
        text-shadow: 2px 2px 4px rgba(102, 126, 234, 0.3);
    }
    
    .subtitle {
        text-align: center;
        color: #2d3748;
        font-size: 1.2rem;
        margin-bottom: 2rem;
        font-weight: 500;
    }
    
    /* h3 제목 스타일 */
    h3 {
        color: #1a202c !important;
        font-weight: 700 !important;
    }
    
    /* 모든 텍스트 요소 기본 색상 */
    .stMarkdown, p, div, span, label {
        color: #2d3748;
    }
    
    /* Streamlit 기본 요소 */
    .element-container {
        color: #2d3748;
    }
    
    /* 질문 카드 */
    .question-card {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        border-radius: 16px;
        padding: 2rem;
        margin: 1.5rem 0;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
    }
    
    .question-text {
        font-size: 1.3rem;
        font-weight: 600;
        color: #1a202c !important;
        margin-bottom: 1rem;
    }
    
    /* 버튼 스타일 */
    .stButton > button {
        width: 100%;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 1rem 2rem;
        font-size: 1.1rem;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.6);
    }
    
    /* 진행률 바 */
    .progress-container {
        margin: 2rem 0;
    }
    
    .progress-text {
        text-align: center;
        color: #1a202c;
        font-weight: 700;
        margin-bottom: 0.5rem;
        font-size: 1.1rem;
    }
    
    /* Streamlit progress bar 스타일 */
    .stProgress > div > div > div > div {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
    }
    
    /* 결과 카드 */
    .result-card {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        border-radius: 20px;
        padding: 3rem;
        color: white;
        text-align: center;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);
        margin: 2rem 0;
    }
    
    .mbti-type {
        font-size: 4rem;
        font-weight: 900;
        margin: 1rem 0;
        text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.2);
    }
    
    /* 라디오 버튼 커스터마이징 */
    .stRadio > label {
        font-weight: 600;
        color: #2d3748;
    }
    
    .stRadio > div {
        background: white;
        padding: 1rem;
        border-radius: 8px;
    }
    
    .stRadio [role="radiogroup"] {
        gap: 0.75rem;
    }
    
    .stRadio label[data-baseweb="radio"] {
        background: #f7fafc;
        padding: 1rem;
        border-radius: 8px;
        border: 2px solid #e2e8f0;
        transition: all 0.2s ease;
    }
    
    .stRadio label[data-baseweb="radio"]:hover {
        border-color: #667eea;
        background: #f0f4ff;
    }
    
    /* 입력 필드 */
    .stTextInput > div > div > input {
        border-radius: 12px;
        border: 2px solid #e2e8f0;
        padding: 0.75rem;
        font-size: 1rem;
    }
    
    .stTextInput > div > div > input:focus {
        border-color: #667eea;
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
    }
</style>
""", unsafe_allow_html=True)

# MBTI 질문 세트
MBTI_QUESTIONS = [
    {
        "dimension": "E/I",
        "question": "주말에 에너지를 충전하는 방법은?",
        "options": {
            "E": "친구들과 만나서 활동적으로 시간을 보낸다",
            "I": "집에서 혼자만의 시간을 가진다"
        }
    },
    {
        "dimension": "E/I",
        "question": "새로운 사람을 만났을 때 당신은?",
        "options": {
            "E": "먼저 말을 걸고 적극적으로 대화를 시작한다",
            "I": "상대방이 말을 걸 때까지 기다리거나 조용히 관찰한다"
        }
    },
    {
        "dimension": "E/I",
        "question": "긴 하루를 보낸 뒤 더 회복이 되는 활동은?",
        "options": {
            "E": "사람들과 이야기하며 기분을 전환한다",
            "I": "조용한 공간에서 혼자만의 시간을 보낸다"
        }
    },
    {
        "dimension": "E/I",
        "question": "새 프로젝트를 시작할 때 자연스러운 접근은?",
        "options": {
            "E": "팀원들과 아이디어 회의를 먼저 잡는다",
            "I": "개인적으로 생각을 정리한 뒤 공유한다"
        }
    },
    {
        "dimension": "E/I",
        "question": "휴가를 계획할 때 더 기대되는 순간은?",
        "options": {
            "E": "여러 사람과 함께할 활동을 상상할 때",
            "I": "조용히 쉬며 나만의 시간을 보낼 때"
        }
    },
    {
        "dimension": "E/I",
        "question": "중요한 결정을 앞두고 조언이 필요할 때?",
        "options": {
            "E": "지인들에게 의견을 물으며 방향을 잡는다",
            "I": "혼자서 충분히 숙고한 뒤 결정한다"
        }
    },
    {
        "dimension": "E/I",
        "question": "새로운 취미를 시작할 때 먼저 하는 일은?",
        "options": {
            "E": "동호회나 모임을 찾아 함께 즐긴다",
            "I": "집에서 혼자 연습하며 익숙해진다"
        }
    },
    {
        "dimension": "E/I",
        "question": "일과 후 에너지를 충전하는 데 더 도움이 되는 것은?",
        "options": {
            "E": "사람들과 대화하며 경험을 나누는 것",
            "I": "조용한 취미 활동으로 마음을 가라앉히는 것"
        }
    },
    {
        "dimension": "S/N",
        "question": "문제를 해결할 때 당신은?",
        "options": {
            "S": "현재의 사실과 구체적인 데이터에 집중한다",
            "N": "미래의 가능성과 전체적인 그림을 본다"
        }
    },
    {
        "dimension": "S/N",
        "question": "새로운 것을 배울 때?",
        "options": {
            "S": "단계별로 구체적인 방법을 알고 싶다",
            "N": "전체적인 개념과 원리를 먼저 이해하고 싶다"
        }
    },
    {
        "dimension": "S/N",
        "question": "업무 보고서를 작성할 때 더 편한 방식은?",
        "options": {
            "S": "사실과 수치를 차례대로 정리한다",
            "N": "핵심 인사이트와 스토리를 중심으로 설명한다"
        }
    },
    {
        "dimension": "S/N",
        "question": "새로운 기술을 접할 때 먼저 떠오르는 생각은?",
        "options": {
            "S": "어떻게 작동하는지 구체적인 방법을 파악한다",
            "N": "이 기술이 가져올 변화와 가능성을 상상한다"
        }
    },
    {
        "dimension": "S/N",
        "question": "일상 속 작은 변화에 대한 반응은?",
        "options": {
            "S": "구체적으로 무엇이 달라졌는지 확인한다",
            "N": "이 변화가 가져올 방향성과 의미를 떠올린다"
        }
    },
    {
        "dimension": "S/N",
        "question": "새로운 아이디어를 들었을 때 관심이 가는 부분은?",
        "options": {
            "S": "당장 적용 가능한 실용적인 요소",
            "N": "장기적 비전과 잠재적 확장성"
        }
    },
    {
        "dimension": "S/N",
        "question": "학습 자료를 선택할 때 선호하는 형식은?",
        "options": {
            "S": "구체적인 예시와 연습 문제",
            "N": "개념을 중심으로 흐름을 설명하는 자료"
        }
    },
    {
        "dimension": "S/N",
        "question": "새로운 장소를 여행할 때 더 신경 쓰는 요소는?",
        "options": {
            "S": "실제 이동 동선과 준비물",
            "N": "그 장소가 주는 분위기와 스토리"
        }
    },
    {
        "dimension": "T/F",
        "question": "친구가 고민을 털어놓을 때?",
        "options": {
            "T": "논리적인 해결책을 제시한다",
            "F": "공감하고 위로해준다"
        }
    },
    {
        "dimension": "T/F",
        "question": "의사결정을 할 때 더 중요하게 생각하는 것은?",
        "options": {
            "T": "객관적인 사실과 논리",
            "F": "사람들의 감정과 관계"
        }
    },
    {
        "dimension": "T/F",
        "question": "팀 프로젝트에서 갈등이 생기면?",
        "options": {
            "T": "근거를 따져가며 공정하게 조율한다",
            "F": "모두의 마음이 다치지 않도록 분위기를 살핀다"
        }
    },
    {
        "dimension": "T/F",
        "question": "칭찬을 받을 때 더 기쁜 표현은?",
        "options": {
            "T": "논리적이고 정확하다는 평가",
            "F": "배려심 있고 따뜻하다는 평가"
        }
    },
    {
        "dimension": "T/F",
        "question": "회의에서 의견이 갈릴 때 당신의 접근은?",
        "options": {
            "T": "데이터와 근거를 제시하며 설득한다",
            "F": "모두의 감정을 고려하여 조율한다"
        }
    },
    {
        "dimension": "T/F",
        "question": "동료가 실수를 했을 때 먼저 떠오르는 생각은?",
        "options": {
            "T": "어떻게 해결하고 예방할지 계획한다",
            "F": "얼마나 당황했을지 공감하고 위로한다"
        }
    },
    {
        "dimension": "T/F",
        "question": "중요한 소식을 전할 때 우선하는 것은?",
        "options": {
            "T": "정보의 정확성과 논리적인 흐름",
            "F": "상대방이 느낄 감정과 배려"
        }
    },
    {
        "dimension": "T/F",
        "question": "자신의 실수를 돌아볼 때 더 중요하게 생각하는 것은?",
        "options": {
            "T": "무엇이 잘못됐는지 분석하는 것",
            "F": "누군가에게 미쳤을 감정적 영향을 살피는 것"
        }
    },
    {
        "dimension": "J/P",
        "question": "여행 계획을 세울 때?",
        "options": {
            "J": "상세한 일정표를 미리 만든다",
            "P": "대략적인 계획만 세우고 즉흥적으로 움직인다"
        }
    },
    {
        "dimension": "J/P",
        "question": "업무나 과제를 처리하는 방식은?",
        "options": {
            "J": "미리미리 계획적으로 처리한다",
            "P": "마감 직전에 집중해서 처리한다"
        }
    },
    {
        "dimension": "J/P",
        "question": "예상치 못한 일정 변경이 생기면?",
        "options": {
            "J": "계획이 흐트러져 불편하지만 다시 정리한다",
            "P": "상황에 맞게 유연하게 방향을 바꾼다"
        }
    },
    {
        "dimension": "J/P",
        "question": "하루를 마무리할 때 만족감을 느끼는 순간은?",
        "options": {
            "J": "해야 할 일을 모두 체크리스트에서 지웠을 때",
            "P": "그날의 흐름에 따라 다양한 경험을 했을 때"
        }
    },
    {
        "dimension": "J/P",
        "question": "갑작스러운 초대나 제안이 있을 때?",
        "options": {
            "J": "일정을 조정해야 해 머릿속으로 계산한다",
            "P": "재미있을 것 같으면 우선 시도해본다"
        }
    },
    {
        "dimension": "J/P",
        "question": "책임을 나눠 맡을 때 선호하는 방식은?",
        "options": {
            "J": "역할과 마감을 명확히 정해두는 것",
            "P": "상황에 따라 자연스럽게 조율하는 것"
        }
    },
    {
        "dimension": "J/P",
        "question": "주말 일정이 비어 있을 때 기분은?",
        "options": {
            "J": "무엇을 할지 정해두지 않아 불안하다",
            "P": "즉흥적으로 떠날 수 있어 설렌다"
        }
    },
    {
        "dimension": "J/P",
        "question": "긴 프로젝트를 진행할 때 더 신경 쓰는 부분은?",
        "options": {
            "J": "일정 관리와 마일스톤 체크",
            "P": "상황에 맞는 새로운 아이디어 적용"
        }
    }
]

def initialize_session_state():
    """세션 상태 초기화"""
    if 'current_question' not in st.session_state:
        st.session_state.current_question = 0
    if 'answers' not in st.session_state:
        st.session_state.answers = {}
    if 'api_key' not in st.session_state:
        st.session_state.api_key = None
    if 'test_started' not in st.session_state:
        st.session_state.test_started = False
    if 'result' not in st.session_state:
        st.session_state.result = None
    if 'selected_questions' not in st.session_state:
        st.session_state.selected_questions = None

def calculate_mbti():
    """MBTI 유형 계산"""
    dimensions = {"E/I": 0, "S/N": 0, "T/F": 0, "J/P": 0}
    
    for answer in st.session_state.answers.values():
        dimension = answer['dimension']
        choice = answer['choice']
        
        if dimension == "E/I":
            dimensions[dimension] += 1 if choice == 'E' else -1
        elif dimension == "S/N":
            dimensions[dimension] += 1 if choice == 'S' else -1
        elif dimension == "T/F":
            dimensions[dimension] += 1 if choice == 'T' else -1
        elif dimension == "J/P":
            dimensions[dimension] += 1 if choice == 'J' else -1
    
    mbti_type = ""
    mbti_type += "E" if dimensions["E/I"] > 0 else "I"
    mbti_type += "S" if dimensions["S/N"] > 0 else "N"
    mbti_type += "T" if dimensions["T/F"] > 0 else "F"
    mbti_type += "J" if dimensions["J/P"] > 0 else "P"
    
    return mbti_type

def get_ai_analysis(mbti_type, api_key):
    """OpenAI API를 사용하여 MBTI 분석 생성"""
    try:
        client = OpenAI(api_key=api_key)
        
        prompt = f"""
        당신은 전문 MBTI 심리 상담사입니다. {mbti_type} 유형에 대해 다음 내용을 포함하여 
        친근하고 공감적인 톤으로 분석해주세요:
        
        1. 이 유형의 핵심 특징 (3-4가지)
        2. 강점 (3가지)
        3. 개발이 필요한 영역 (2-3가지)
        4. 추천하는 직업군 (3-5가지)
        5. 이 유형과 잘 맞는 MBTI 유형
        6. 일상에서 활용할 수 있는 조언
        
        각 섹션을 명확히 구분하고, 이모지를 적절히 사용하여 읽기 쉽게 작성해주세요.
        전체 길이는 500-700자 정도로 작성해주세요.
        """
        
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "당신은 친절하고 전문적인 MBTI 심리 상담사입니다."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=1500
        )
        
        return response.choices[0].message.content
    
    except Exception as e:
        return f"AI 분석 생성 중 오류가 발생했습니다: {str(e)}"

def main():
    initialize_session_state()
    
    # 헤더
    st.markdown('<div class="main-container">', unsafe_allow_html=True)
    st.markdown("""
    <div style="text-align: center; margin-bottom: 2rem;">
        <h1 style="font-size: 3.5rem; font-weight: 900; color: #1a202c; 
                   margin-bottom: 0.5rem; letter-spacing: -0.02em;">
            🧠 AI MBTI 성격 테스트
        </h1>
        <p style="font-size: 1.3rem; color: #4a5568; font-weight: 500;">
            AI가 분석하는 나의 성격 유형을 알아보세요
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # API 키 입력 (시작 전)
    if not st.session_state.test_started:
        st.markdown("### 🔑 시작하기 전에")
        st.markdown("""
        <div style="background: #ebf4ff; border-left: 4px solid #667eea; padding: 1rem; 
                    border-radius: 8px; margin: 1rem 0; color: #2d3748;">
            OpenAI API 키를 입력해주세요. API 키는 
            <a href="https://platform.openai.com/api-keys" target="_blank" 
               style="color: #667eea; font-weight: 600;">OpenAI Platform</a>에서 발급받을 수 있습니다.
        </div>
        """, unsafe_allow_html=True)
        
        api_key = st.text_input(
            "OpenAI API Key",
            type="password",
            placeholder="sk-proj-..."
        )
        
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            if st.button("🚀 테스트 시작하기", use_container_width=True):
                if api_key:
                    st.session_state.api_key = api_key
                    st.session_state.selected_questions = random.sample(MBTI_QUESTIONS, 16)
                    st.session_state.current_question = 0
                    st.session_state.answers = {}
                    st.session_state.result = None
                    st.session_state.test_started = True
                    st.rerun()
                else:
                    st.error("API 키를 입력해주세요!")
    
    # 테스트 진행
    elif st.session_state.result is None:
        current_q = st.session_state.current_question
        question_pool = st.session_state.selected_questions or MBTI_QUESTIONS
        total_q = len(question_pool)
        
        # 진행률 표시
        progress = current_q / total_q
        st.markdown(f'<div class="progress-text">진행률: {current_q}/{total_q} ({int(progress*100)}%)</div>', unsafe_allow_html=True)
        st.progress(progress)

        if current_q < total_q:
            question_data = question_pool[current_q]
            
            # 질문 카드
            st.markdown('<div class="question-card">', unsafe_allow_html=True)
            st.markdown(f'<div class="question-text">Q{current_q + 1}. {question_data["question"]}</div>', unsafe_allow_html=True)
            
            # 선택지
            option_keys = list(question_data["options"].keys())
            answer = st.radio(
                "선택해주세요:",
                options=[question_data["options"][key] for key in option_keys],
                key=f"q_{current_q}",
                label_visibility="collapsed"
            )
            st.markdown('</div>', unsafe_allow_html=True)
            
            # 다음 버튼
            col1, col2, col3 = st.columns([1, 2, 1])
            with col2:
                if st.button("다음 ➡️", use_container_width=True):
                    # 답변 저장
                    selected_key = option_keys[0] if answer == question_data["options"][option_keys[0]] else option_keys[1]
                    st.session_state.answers[current_q] = {
                        'dimension': question_data['dimension'],
                        'choice': selected_key
                    }
                    st.session_state.current_question += 1
                    st.rerun()
        
        else:
            # 모든 질문 완료 - 결과 계산
            with st.spinner("🤖 AI가 당신의 성격을 분석하고 있습니다..."):
                mbti_type = calculate_mbti()
                analysis = get_ai_analysis(mbti_type, st.session_state.api_key)
                st.session_state.result = {
                    'type': mbti_type,
                    'analysis': analysis
                }
                st.rerun()
    
    # 결과 표시
    else:
        st.balloons()
        
        st.markdown('<div class="result-card">', unsafe_allow_html=True)
        st.markdown("### 🎉 테스트 완료!")
        st.markdown(f'<div class="mbti-type">{st.session_state.result["type"]}</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
        
        st.markdown("### 📊 AI 성격 분석")
        st.markdown(f"""
        <div style="background: white; padding: 2rem; border-radius: 16px; 
                    box-shadow: 0 4px 15px rgba(0,0,0,0.1); line-height: 1.8;">
            {st.session_state.result['analysis']}
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # 다시 시작 버튼
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            if st.button("🔄 다시 테스트하기", use_container_width=True):
                st.session_state.current_question = 0
                st.session_state.answers = {}
                st.session_state.result = None
                st.session_state.test_started = False
                st.session_state.selected_questions = None
                st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # 푸터
    st.markdown("""
    <div style="text-align: center; color: white; margin-top: 2rem; padding: 1rem;">
        <p>Made with ❤️ using Streamlit & OpenAI</p>
        <p style="font-size: 0.9rem; opacity: 0.8;">
            이 테스트는 참고용이며, 전문적인 심리 평가를 대체하지 않습니다.
        </p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
