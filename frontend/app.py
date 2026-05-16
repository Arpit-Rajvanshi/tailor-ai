import streamlit as st
import requests
import os
import uuid
import time
from dotenv import load_dotenv

# Page Config
st.set_page_config(
    page_title="TailorTalk AI | Intelligent Workspace",
    page_icon="🧠",
    layout="wide"
)

# Load context
load_dotenv()
API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000")

# Import premium components
from frontend.components.sidebar import render_sidebar
from frontend.components.chat_ui import render_chat_message, render_typing_indicator, render_empty_state, render_hero

# Design System Injection
def inject_design_system():
    try:
        with open("frontend/assets/style.css") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    except Exception:
        pass

inject_design_system()

# State Management
if "session_id" not in st.session_state:
    st.session_id = str(uuid.uuid4())
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar Navigation
render_sidebar()

# Main Canvas
col1, col2, col3 = st.columns([1, 4, 1])

with col2:
    # 1. Hero Experience
    render_hero()

    # 2. Discovery Canvas (Chat)
    chat_canvas = st.container()
    
    with chat_canvas:
        st.markdown('<div class="chat-wrapper">', unsafe_allow_html=True)
        if not st.session_state.messages:
            render_empty_state()
        else:
            for msg in st.session_state.messages:
                render_chat_message(msg["role"], msg["content"], msg.get("files", []))
        st.markdown('</div>', unsafe_allow_html=True)

    # 3. Input Protocol
    st.markdown('<div style="height: 140px;"></div>', unsafe_allow_html=True)
    
    prompt = st.chat_input("Enter discovery query...")

    if prompt:
        st.session_state.messages.append({"role": "user", "content": prompt})
        with chat_canvas:
            st.markdown('<div class="chat-wrapper">', unsafe_allow_html=True)
            render_chat_message("user", prompt)
            st.markdown('</div>', unsafe_allow_html=True)
        
        with chat_canvas:
            st.markdown('<div class="chat-wrapper">', unsafe_allow_html=True)
            typing_placeholder = st.empty()
            with typing_placeholder:
                render_typing_indicator()
            st.markdown('</div>', unsafe_allow_html=True)
                
        try:
            start_t = time.time()
            response = requests.post(
                f"{API_BASE_URL}/chat",
                json={"message": prompt, "session_id": st.session_state.session_id},
                timeout=50
            )
            response.raise_for_status()
            data = response.json()
            
            duration = time.time() - start_t
            if duration < 1.2: time.sleep(1.2 - duration)
            
            reply = data.get("reply", "Discovery sequence completed.")
            files = data.get("files", [])
            
            st.session_state.messages.append({"role": "ai", "content": reply, "files": files})
            typing_placeholder.empty()
            st.rerun()
                
        except Exception as e:
            typing_placeholder.empty()
            err_msg = "Connection error: Failed to communicate with the discovery core."
            st.error(err_msg)
            st.session_state.messages.append({"role": "ai", "content": err_msg, "files": []})
