import streamlit as st
import pandas as pd

st.set_page_config(page_title="刷题App", page_icon="📘", layout="centered")
st.title("📘 在线刷题App")

# 上传Excel题库
uploaded_file = st.file_uploader("📂 上传Excel题库", type=["xlsx"])

if uploaded_file:
    df = pd.read_excel(uploaded_file).dropna(subset=["题目"])  # 读取题库
    st.success(f"题库导入成功！共 {len(df)} 道题")

    # 初始化状态
    if "score" not in st.session_state:
        st.session_state.score = 0
        st.session_state.total = 0
        st.session_state.index = 0

    # 显示当前题目
    if st.session_state.index < len(df):
        question = df.iloc[st.session_state.index]
        q_type = question["题型"]
        q_text = question["题目"]
        options = [str(question.get(c)) for c in ["选项A","选项B","选项C","选项D"] if pd.notna(question.get(c))]
        answer = str(question["答案"]).replace("，",",").split(",")

        st.subheader(f"第 {st.session_state.index+1} 题：{q_text}")

        # 题型判断
        if q_type == "单选":
            user_answer = st.radio("请选择一个答案：", options, index=None, key=f"q{st.session_state.index}")
        elif q_type == "多选":
            user_answer = st.multiselect("请选择多个答案：", options, key=f"q{st.session_state.index}")
        elif q_type == "判断":
            user_answer = st.radio("请选择：", options, index=None, key=f"q{st.session_state.index}")
        else:
            st.warning("❓ 未知题型，请检查Excel文件")
            user_answer = None

        if st.button("提交答案"):
            st.session_state.total += 1

            # 正确答案对应的文本
            correct_options = []
            for a in answer:
                idx = ord(a.strip().upper()) - ord("A")
                if 0 <= idx < len(options):
                    correct_options.append(options[idx])

            # 判定正确性
            if q_type in ["单选", "判断"]:
                if user_answer in correct_options:
                    st.success("✅ 回答正确！")
                    st.session_state.score += 1
                else:
                    st.error(f"❌ 回答错误，正确答案是: {', '.join(correct_options)}")
            elif q_type == "多选":
                if set(user_answer) == set(correct_options):
                    st.success("✅ 回答正确！")
                    st.session_state.score += 1
                else:
                    st.error(f"❌ 回答错误，正确答案是: {', '.join(correct_options)}")

            st.info(f"当前得分: {st.session_state.score} / {st.session_state.total}")

            # 进入下一题
            st.session_state.index += 1
            st.rerun()

    else:
        st.success("🎉 题目全部答完啦！")
        st.info(f"最终得分: {st.session_state.score} / {st.session_state.total}")
        if st.button("重新开始"):
            st.session_state.score = 0
            st.session_state.total = 0
            st.session_state.index = 0
            st.rerun()
