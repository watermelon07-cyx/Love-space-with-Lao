import streamlit as st
import os
import json
import base64
from datetime import datetime

# --- 1. 页面配置 (这是设置网页标题和图标的) ---
st.set_page_config(
    page_title="西瓜 & 老珈林的专属空间",
    page_icon="🍉",
    layout="centered"
)

# --- 2. 初始化数据保存功能 ---
DATA_FILE = "love_data.json"
IMG_DIR = "uploaded_images"

# 如果没有放图片的文件夹，就创建一个
if not os.path.exists(IMG_DIR):
    os.makedirs(IMG_DIR)

# 读取历史消息
def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

# 保存新消息
def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

# --- 3. 侧边栏设计 ---
with st.sidebar:
    st.title("💖 爱情控制台")
    st.write(f"欢迎来到 **陈奕希 (西瓜)** 和 **老珈林** 的小窝")
    st.divider()
    
    # 身份选择
    user = st.radio("你是谁？", ["西瓜 🍉", "老珈林 🐱"])
    
    st.divider()
    # 图片上传功能
    uploaded_file = st.file_uploader("上传一张照片做纪念", type=['png', 'jpg', 'jpeg'])
    if uploaded_file is not None:
        # 保存图片
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        file_path = os.path.join(IMG_DIR, f"{timestamp}_{uploaded_file.name}")
        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())
        
        # 把图片信息写入聊天记录
        messages = load_data()
        messages.append({
            "role": user,
            "type": "image",
            "content": file_path,
            "time": datetime.now().strftime("%Y-%m-%d %H:%M")
        })
        save_data(messages)
        st.success("照片上传成功！快去主界面看看吧！")
        st.rerun() # 刷新页面

    st.info("💡 提示：这里就像 ChatGPT 一样，在下方输入框告诉对方你想说的话。")

# --- 4. 主界面 (模仿 ChatGPT) ---

st.title("👩‍❤️‍👨 西瓜 & 老珈林 Love Space")
st.caption("“每一句想说的话，每一张照片，都是我们的纪念。”")

# 加载并显示历史消息
messages = load_data()

for msg in messages:
    # 根据是谁发的，显示不同的头像
    avatar = "🍉" if msg["role"] == "西瓜 🍉" else "🐱"
    
    # 使用 Streamlit 的 chat_message 组件，完美复刻 ChatGPT 体验
    with st.chat_message(name=msg["role"], avatar=avatar):
        st.write(f"**{msg['role']}** _({msg['time']})_")
        if msg["type"] == "text":
            st.write(msg["content"])
        elif msg["type"] == "image":
            # 显示图片
            if os.path.exists(msg["content"]):
                st.image(msg["content"], use_container_width=True)
            else:
                st.error("图片似乎丢失了...")

# --- 5. 输入框区域 ---
# 这里的 prompt 就是用户输入的内容
if prompt := st.chat_input("想对 TA 说点什么..."):
    # 1. 显示用户输入
    with st.chat_message(user, avatar="🍉" if user == "西瓜 🍉" else "🐱"):
        st.write(prompt)
    
    # 2. 保存到数据文件
    new_msg = {
        "role": user,
        "type": "text",
        "content": prompt,
        "time": datetime.now().strftime("%Y-%m-%d %H:%M")
    }
    messages.append(new_msg)
    save_data(messages)
    
    # 强制刷新以更新显示
    st.rerun()
