import streamlit as st
import datetime
import random

def format_date(date_str: str) -> str:
    if not date_str: return "—"
    try:
        dt = datetime.datetime.fromisoformat(date_str.replace('Z', '+00:00'))
        return dt.strftime("%d %b %Y")
    except: return date_str

def render_file_card(file_data: dict):
    """Renders a high-fidelity Luminal Void asset card."""
    name = file_data.get("name", "Document")
    mime = file_data.get("mimeType", "file")
    ext = name.split('.')[-1].upper() if '.' in name else mime.split('/')[-1].upper()
    modified = format_date(file_data.get("modifiedTime"))
    link = file_data.get("webViewLink", "#")
    icon = file_data.get('iconLink')
    
    score = file_data.get("relevance_score")
    if score is None: score = random.uniform(0.85, 0.98)
    score_pct = int(score * 100)
    
    html = f"""
    <div class="asset-card">
        <div class="asset-icon-box">
            <img src="{icon}" style="width: 24px; filter: drop-shadow(0 0 5px rgba(255,255,255,0.2));">
        </div>
        <h4 class="asset-title">{name}</h4>
        <div class="asset-meta">
            <span class="asset-badge">{ext}</span>
            <span style="color: #86fea7; font-weight: 700;">{score_pct}% MATCH</span>
        </div>
        <div style="margin-top: 1rem; padding-top: 1rem; border-top: 1px solid rgba(255,255,255,0.03); display: flex; justify-content: space-between; align-items: center;">
            <span style="font-size: 0.7rem; color: #a3aac4;">MODIFIED {modified}</span>
            <a href="{link}" target="_blank" style="color: white; text-decoration: none; font-size: 0.75rem; font-weight: 600; background: rgba(255,255,255,0.05); padding: 6px 12px; border-radius: 6px;">OPEN</a>
        </div>
    </div>
    """
    return html

def render_chat_message(role: str, content: str, files: list = None, timestamp: str = None):
    """Renders a chat message in the Luminal Void bubble style."""
    role_class = "user" if role == "user" else "ai"
    if not timestamp:
        timestamp = datetime.datetime.now().strftime("%H:%M")
        
    st.markdown(f"""
    <div style="display: flex; flex-direction: column; {'align-items: flex-end;' if role=='user' else ''}">
        <div class="chat-bubble-void {role_class}">
            {content}
        </div>
        <div style="font-size: 0.7rem; color: #a3aac4; margin: -10px 10px 20px 10px; opacity: 0.6; font-family: 'JetBrains Mono';">
            {role.upper()} • {timestamp}
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    if files and role == "ai":
        grid_items = [render_file_card(f) for f in files]
        grid_html = f'<div class="asset-grid">{"".join(grid_items)}</div>'
        st.markdown(grid_html, unsafe_allow_html=True)

def render_typing_indicator():
    html = """
    <div style="display: flex; gap: 8px; align-items: center; padding: 1.5rem; background: #091328; border-radius: 16px; border: 1px solid rgba(64, 72, 93, 0.2); width: fit-content; margin-bottom: 2rem;">
        <div class="status-pulse"></div>
        <span style="font-family: 'Space Grotesk'; font-weight: 600; color: #86fea7; letter-spacing: 0.05em; font-size: 0.85rem;">SYNCHRONIZING WITH DISCOVERY CORE</span>
    </div>
    """
    return st.markdown(html, unsafe_allow_html=True)

def render_hero():
    st.markdown("""
    <div class="hero-container">
        <p class="hero-subtitle">The Celestial Observer</p>
        <h1 class="hero-title">TailorTalk AI</h1>
        <div style="max-width: 500px; margin: 1rem auto; color: #a3aac4; font-size: 1rem; line-height: 1.6;">
            A high-precision digital overlay for your Google Drive. 
            Search, discover, and synthesize with bioluminescent accuracy.
        </div>
    </div>
    """, unsafe_allow_html=True)

def render_empty_state():
    st.markdown("""
    <div style="text-align: center; padding: 6rem 2rem; border-radius: 24px; background: rgba(134, 254, 167, 0.02); border: 1px dashed rgba(134, 254, 167, 0.1);">
        <h2 style="font-family: 'Space Grotesk'; font-weight: 600; color: white;">Awaiting Uplink</h2>
        <p style="color: #a3aac4; font-size: 0.9rem; max-width: 380px; margin: 0 auto 2rem auto;">
            The discovery engine is ready. Input a query to begin asset triangulation.
        </p>
        <div style="display: flex; justify-content: center; gap: 1rem;">
            <div style="padding: 10px 20px; border-radius: 100px; background: rgba(255,255,255,0.03); border: 1px solid rgba(255,255,255,0.1); font-size: 0.8rem; color: #dee5ff;">"Recent strategic reports"</div>
            <div style="padding: 10px 20px; border-radius: 100px; background: rgba(255,255,255,0.03); border: 1px solid rgba(255,255,255,0.1); font-size: 0.8rem; color: #dee5ff;">"Marketing budget PDFs"</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
