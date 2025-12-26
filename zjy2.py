import streamlit as st
import datetime

# 页面配置
st.set_page_config(page_title="个人简历生成器", layout="wide", initial_sidebar_state="collapsed")
st.title("个人简历生成器")

# 自定义CSS美化样式
st.markdown("""
    <style>
    .stTextInput, .stTextArea, .stSelectbox, .stSlider, .stFileUploader {
        margin-bottom: 15px;
    }
    .skill-bar {
        height: 8px;
        border-radius: 4px;
        margin-top: 5px;
        background-color: #333;
    }
    .skill-fill {
        height: 100%;
        border-radius: 4px;
        background-color: #007bff;
    }
    </style>
    """, unsafe_allow_html=True)

# 分栏布局：左侧表单，右侧预览
col1, col2 = st.columns([1, 2], gap="large")

# 左侧：个人信息表单
with col1:
    st.subheader("📝 个人信息表单")
    # 基础信息卡片
    with st.container(border=True):
        st.write("### 基础信息")
        name = st.text_input("姓名", placeholder="请输入您的姓名")
        gender = st.radio("性别", ["男", "女", "其他"], horizontal=True)
        phone = st.text_input("手机号", placeholder="请输入手机号")
        email = st.text_input("邮箱", placeholder="请输入邮箱地址")
        birth = st.date_input("出生日期", datetime.date(2004, 12, 24))
        work_years = st.number_input("工作年限（年）", min_value=0, step=1, value=0)
        salary = st.text_input("期望薪资", placeholder="如：15k-20k")

    # 技能信息卡片
    with st.container(border=True):
        st.write("### 技能信息")
        skills = st.multiselect("掌握技能", ["Java", "Python", "HTML/CSS", "JavaScript", "SQL", "Vue", "React"])
        skill_score = {}
        for skill in skills:
            skill_score[skill] = st.slider(f"{skill}熟练度", 0, 10, 5)

    # 个人简介与项目经验
    with st.container(border=True):
        st.write("### 个人介绍")
        intro = st.text_area("个人简介", height=100, placeholder="请简要介绍自己的工作经历、专业能力等")
        project = st.text_area("项目经验", height=100, placeholder="请描述参与的项目经验、职责与成果")

    # 头像上传
    avatar = st.file_uploader("🖼️ 上传头像", type=["png", "jpg", "jpeg"])

# 右侧：简历实时预览
with col2:
    st.subheader("📄 简历实时预览")
    if name:
        # 简历头部卡片
        with st.container(border=True):
            header_col1, header_col2 = st.columns([1, 3])
            with header_col1:
                # 修复use_column_width弃用问题，改用width参数
                if avatar:
                    st.image(avatar, width=150)
                else:
                    st.image("https://via.placeholder.com/150", width=150)
            with header_col2:
                st.title(name, anchor=False)
                st.write(f"**性别**：{gender}")
                st.write(f"**工作年限**：{work_years}年")
                st.write(f"**期望薪资**：{salary if salary else '面议'}")
                st.write(f"**联系方式**：{phone} | {email}")
                st.write(f"**出生日期**：{birth.strftime('%Y-%m-%d')}")

        # 个人简介卡片
        with st.container(border=True):
            st.subheader("个人简介", anchor=False)
            st.write(intro if intro else "暂无个人简介，可在左侧表单补充")

        # 专业技能卡片
        with st.container(border=True):
            st.subheader("专业技能", anchor=False)
            if skills:
                for skill, score in skill_score.items():
                    st.write(f"{skill}")
                    st.markdown(f'<div class="skill-bar"><div class="skill-fill" style="width: {score*10}%"></div></div>', unsafe_allow_html=True)
            else:
                st.write("暂无技能信息，可在左侧表单选择技能并设置熟练度")

        # 项目经验卡片
        with st.container(border=True):
            st.subheader("项目经验", anchor=False)
            st.write(project if project else "暂无项目经验，可在左侧表单补充")
    else:
        st.info("请在左侧填写姓名后，简历将实时预览在这里～", icon="ℹ️")
