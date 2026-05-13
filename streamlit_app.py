import streamlit as st
import pandas as pd
import numpy as np

# 여기서부터 자유롭게 작성하세요

# ── 예시 구조 (지우고 새로 써도 됩니다) ────────────────

st.title("야구선수 기록 비교")           # ← 제목을 바꾸세요
st.caption("10강 실습 과제")

# [텍스트]
st.header("야구선수 비교")
st.write("이 대시보드는 야구선수의 타율, 홈런, 안타 수를 비교하는 대시보드입니다.")  # ← 내용을 채우세요

# [데이터]
st.header("데이터")
data = {
    "선수": ["A", "B", "C"],        # ← 실제 데이터로 바꾸세요
    "타율": [0.3, 0.35, 0.25],
    "홈런수": [20, 15, 30],
    "안타수": [200, 160, 150]
}
df = pd.DataFrame(data)
st.dataframe(df)

# [위젯 + 위젯-화면 연동]
st.header("선수별 기록 확인")
선택 = st.selectbox("선수를 선택하세요", df["선수"])   # ← 위젯 추가
선택값 = df[df["선수"] == 선택]
st.write(f"선택한 선수는 {선택}입니다.")

st.metric(label="타율", value=선택값["타율"].values[0])
st.metric(label="홈런수", value=선택값["홈런수"].values[0])
st.metric(label="안타수", value=선택값["안타수"].values[0])                  # ← 위젯 값에 따라 화면 변경

# [차트]
st.header("차트")
차트선택 = st.radio("비교할 항목을 선택하세요", ["타율", "홈런수", "안타수"])
st.bar_chart(df.set_index("선수")[[차트선택]])
