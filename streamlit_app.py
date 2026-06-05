import streamlit as st

st.title("놀이기구 탑승 가능 여부 확인")

# 사용자로부터 키 입력 받기 (기본값 130, 최소 0, 최대 250)
height = st.number_input('키를 입력하세요 (cm):', min_value=0, max_value=250, value=130, step=1)

# 조건문 처리 및 스트림릿 화면에 출력
if height < 100:
    st.error('🚫 탑승 불가')
elif 100 <= height < 130:
    st.warning('⚠️ 보호자 동행 필요')
elif 130 <= height < 195:
    st.success('✅ 탑승 가능')
else:
    st.error('🚫 탑승 불가 (신장 제한 초과)')