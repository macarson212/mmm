# 📘 在线刷题App

这是一个基于 [Streamlit](https://streamlit.io) 的在线刷题应用。支持 **单选、多选、判断** 三种题型。

## 功能
- 从Excel导入题库
- 随机出题
- 自动判分
- 完成后显示总分

## 使用方法

### 本地运行
1. 安装依赖：
   ```bash
   pip install streamlit pandas openpyxl
   ```
2. 运行：
   ```bash
   streamlit run app.py
   ```
3. 打开浏览器访问 `http://localhost:8501`

### 部署到 Streamlit Cloud
1. 把本项目上传到GitHub
2. 登录 [Streamlit Cloud](https://streamlit.io/cloud)，用GitHub账号登录
3. 新建应用，选择本仓库
4. 等待部署成功，你会得到一个永久网址，比如：
   ```
   https://yourapp.streamlit.app
   ```

## 示例题库
见 `sample_questions.xlsx`
