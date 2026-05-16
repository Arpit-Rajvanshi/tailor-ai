import streamlit as st

def render_sidebar():
    with st.sidebar:
        # Luminal Void Branding
        st.markdown("""
            <div style="padding: 2rem 0; text-align: center;">
                <div style="font-family: 'Space Grotesk'; font-size: 1.5rem; font-weight: 700; color: white; letter-spacing: -0.05em;">
                    <span style="color: #86fea7;">T</span>T <span style="font-weight: 300; opacity: 0.5;">CORE</span>
                </div>
            </div>
        """, unsafe_allow_html=True)
        
        # Connection Status Widget
        st.markdown("""
            <div class="sidebar-widget">
                <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 0.5rem;">
                    <span style="font-size: 0.7rem; font-weight: 700; color: #a3aac4; letter-spacing: 0.1em;">UPLINK STATUS</span>
                    <span style="font-size: 0.65rem; color: #86fea7; font-weight: 800;">ENCRYPTED</span>
                </div>
                <div style="display: flex; align-items: center;">
                    <div class="status-pulse"></div>
                    <span style="font-size: 0.85rem; color: #dee5ff; font-weight: 600;">Google Drive Connected</span>
                </div>
            </div>
        """, unsafe_allow_html=True)
        
        # Intelligence Core
        st.markdown("""
            <div class="sidebar-widget">
                <div style="font-size: 0.7rem; font-weight: 700; color: #a3aac4; letter-spacing: 0.1em; margin-bottom: 0.75rem;">INTELLIGENCE TIER</div>
                <div style="font-size: 0.9rem; font-weight: 600; color: #3b82f6;">Gemini 2.5 Flash</div>
                <div style="font-size: 0.7rem; color: #71717a; margin-top: 4px;">Latency: 840ms</div>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<div style='margin: 2rem 0; font-family: Space Grotesk; font-size: 0.8rem; font-weight: 600; color: #a3aac4; letter-spacing: 0.1em;'>TRIANGULATION PARAMS</div>", unsafe_allow_html=True)
        
        # Sliders with custom styling from CSS
        st.slider("Relevance Delta", 0, 100, 85)
        st.selectbox("Asset Protocol", ["All Assets", "Document Objects", "Spreadsheet Tables", "Presentation Slides"])
        
        st.markdown("<div style='margin-top: 2rem;'></div>", unsafe_allow_html=True)
        
        if st.button("RESET SESSION VOID", use_container_width=True):
            st.session_state.messages = []
            st.rerun()
            
        # Analytics Mini-Panel
        st.markdown("""
            <div style="margin-top: auto; padding: 1rem; border-top: 1px solid rgba(255,255,255,0.05);">
                <div style="display: flex; justify-content: space-between; font-size: 0.7rem; color: #a3aac4; margin-bottom: 4px;">
                    <span>Total Index</span><span style="color: white;">1,248</span>
                </div>
                <div style="display: flex; justify-content: space-between; font-size: 0.7rem; color: #a3aac4; margin-bottom: 4px;">
                    <span>Peak QPS</span><span style="color: white;">4.2</span>
                </div>
                <div style="display: flex; justify-content: space-between; font-size: 0.7rem; color: #a3aac4;">
                    <span>Confidence</span><span style="color: #86fea7;">99.1%</span>
                </div>
            </div>
        """, unsafe_allow_html=True)
