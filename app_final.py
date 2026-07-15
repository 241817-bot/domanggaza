import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import json

# 1. 페이지 설정
st.set_page_config(
    page_title='국어 규범 통합 학습 시스템 v7.0',
    layout='wide',
    page_icon='🌟'
)

# 2. 데이터베이스 정의
EDU_DB = {
    'phonology': {
        'title': '🔊 음운 학습',
        'rules': [
            {'id': '제18항', 'name': '비음화', 'desc': '파열음(ㄱ,ㄷ,ㅂ)이 비음을 만나면 비음(ㅇ,ㄴ,ㅁ)으로 변해요.', 'ex': '국물[궁물]', 'corpus': ['국물 요리가 맛있다.', '닫는 문을 조심하세요.']}
        ],
        'quiz': {'q': "'부엌문'의 올바른 발음은 [부엉문]이다?", 'a': 'O', 'reason': 'ㄱ(ㅋ)이 ㅁ을 만나 ㅇ으로 변하는 비음화 현상입니다.'}
    },
    'sentence': {
        'title': '📝 문장 부호',
        'rules': [
            {'id': '부록 1-1', 'name': '마침표', 'desc': '문장이 끝났음을 알려주는 가장 기본적인 신호예요.', 'ex': '오늘 날씨가 참 좋다.', 'corpus': ['끝까지 해보자.', '서울은 대한민국의 수도이다.']}
        ],
        'quiz': {'q': "'철수야, 어디 가니.' 문장 끝에 마침표를 쓰는 것이 원칙이다?", 'a': 'X', 'reason': '의문문 끝에는 물음표(?)를 써야 합니다.'}
    },
    'word': {
        'title': '🧩 단어 형성',
        'rules': [
            {'id': '제30항', 'name': '사이시옷', 'desc': '합성어 사이에서 소리가 덧날 때 시옷을 받쳐 적어요.', 'ex': '나뭇잎, 냇물', 'corpus': ['나뭇잎이 떨어지다.', '냇물이 흐른다.']}
        ],
        'quiz': {'q': "'해님'은 사이시옷 규정에 따라 '햇님'으로 적어야 한다?", 'a': 'X', 'reason': "해+님은 접미사 결합이므로 사이시옷을 쓰지 않는 '해님'이 맞습니다."}
    },
    'exception': {
        'title': '⚠️ 예외(다만)',
        'rules': [
            {'id': '제47항 다만', 'name': '보조 용언 예외', 'desc': '앞말에 조사가 붙으면 반드시 띄어 써야 해요.', 'ex': '놀아만 나는구나', 'corpus': ['비가 올 듯도 하다.', '그는 아는 척만 한다.']}
        ],
        'quiz': {'q': "'책을 읽어본다'는 반드시 '읽어 본다'로만 써야 한다?", 'a': 'X', 'reason': '일반 보조 용언은 붙여 쓰는 것도 허용됩니다.'}
    }
}

# 3. 세션 상태 초기화 (점수 기록)
if 'scores' not in st.session_state:
    st.session_state.scores = {k: False for k in EDU_DB.keys()}

# 4. 사이드바 메인 메뉴
st.sidebar.title('🎓 학습 센터')
category = st.sidebar.radio('영역 선택', list(EDU_DB.keys()), format_func=lambda x: EDU_DB[x]['title'])

# 5. 메인 레이아웃
st.title(f'📘 {EDU_DB[category]["title"]}')
st.markdown('---')

col1, col2 = st.columns([2, 1])

with col1:
    st.subheader('📖 핵심 규정 학습')
    for rule in EDU_DB[category]['rules']:
        with st.container():
            st.markdown(f"### {rule['name']} <small style='color:gray;'>({rule['id']})</small>", unsafe_allow_html=True)
            st.write(rule['desc'])
            st.success(f"📌 **예시:** {rule['ex']}")
    
    st.markdown('---')
    st.subheader('🧠 실전 퀴즈')
    quiz = EDU_DB[category]['quiz']
    st.markdown(f"**Q. {quiz['q']}**")
    
    ans_col1, ans_col2 = st.columns(2)
    if ans_col1.button('O (맞음)', use_container_width=True):
        if quiz['a'] == 'O':
            st.balloons()
            st.success(f"정답입니다! 🎉\n{quiz['reason']}")
            st.session_state.scores[category] = True
        else:
            st.error(f"틀렸습니다. 😢\n{quiz['reason']}")
            
    if ans_col2.button('X (틀림)', use_container_width=True):
        if quiz['a'] == 'X':
            st.balloons()
            st.success(f"정답입니다! 🎉\n{quiz['reason']}")
            st.session_state.scores[category] = True
        else:
            st.error(f"틀렸습니다. 😢\n{quiz['reason']}")

with col2:
    st.subheader('🏆 나의 성취도')
    total_done = sum(st.session_state.scores.values())
    pct = (total_done / len(EDU_DB)) * 100
    
    fig = go.Figure(go.Pie(
        values=[total_done, len(EDU_DB) - total_done],
        labels=['완료', '미완료'],
        hole=.7,
        marker_colors=['#55efc4', '#dfe6e9'],
        textinfo='none'
    ))
    fig.update_layout(showlegend=False, margin=dict(t=0, b=0, l=0, r=0), height=200)
    st.plotly_chart(fig, use_container_width=True)
    st.metric('학습 진행률', f'{int(pct)}%')

    st.markdown('---')
    st.subheader('🔍 말뭉치 예문')
    for ex in EDU_DB[category]['rules'][0]['corpus']:
        st.info(f'“{ex}”')