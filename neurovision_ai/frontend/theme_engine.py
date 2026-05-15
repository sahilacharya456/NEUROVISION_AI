"""
NeuroVision AI - Theme Engine
Multi-theme support with smooth transitions
"""

import random

import streamlit as st

THEMES = {
    "cyberpunk": {
        "name": "Cyberpunk Neon",
        "font_heading": "'Orbitron', sans-serif",
        "font_body": "'Inter', -apple-system, sans-serif",
        "font_label": "'Rajdhani', sans-serif",
        "primary": "#00FFFF",
        "secondary": "#FF00FF",
        "accent": "#00FF00",
        "background": "#0a0a0f",
        "background_gradient": "linear-gradient(135deg, #0a0a0f 0%, #1a0a1a 50%, #0a1a0a 100%)",
        "card_bg": "rgba(20, 20, 35, 0.8)",
        "text": "#FFFFFF",
        "text_muted": "#888899",
        "glow": "0 0 30px rgba(0, 255, 255, 0.4)",
        "border": "rgba(0, 255, 255, 0.2)"
    },
    "tesla": {
        "name": "Tesla Dark",
        "font_heading": "'Orbitron', sans-serif",
        "font_body": "'Inter', -apple-system, sans-serif",
        "font_label": "'Rajdhani', sans-serif",
        "primary": "#3B9EFF",
        "secondary": "#6B5CE7",
        "accent": "#FFFFFF",
        "background": "#000000",
        "background_gradient": "linear-gradient(135deg, #000000 0%, #0a0a0f 50%, #1a1a1a 100%)",
        "card_bg": "rgba(23, 26, 32, 0.9)",
        "text": "#FFFFFF",
        "text_muted": "#888899",
        "glow": "0 0 20px rgba(59, 158, 255, 0.3)",
        "border": "rgba(59, 158, 255, 0.2)"
    },
    "matrix": {
        "name": "Matrix Green",
        "font_heading": "'Orbitron', sans-serif",
        "font_body": "'Inter', -apple-system, sans-serif",
        "font_label": "'Rajdhani', sans-serif",
        "primary": "#00FF00",
        "secondary": "#008800",
        "accent": "#00FF66",
        "background": "#0D0D0D",
        "background_gradient": "linear-gradient(135deg, #0D0D0D 0%, #0a150a 50%, #0a0a0d 100%)",
        "card_bg": "rgba(0, 20, 0, 0.8)",
        "text": "#00FF00",
        "text_muted": "#006600",
        "glow": "0 0 30px rgba(0, 255, 0, 0.4)",
        "border": "rgba(0, 255, 0, 0.2)"
    },
    "holographic": {
        "name": "Holographic Blue",
        "font_heading": "'Orbitron', sans-serif",
        "font_body": "'Inter', -apple-system, sans-serif",
        "font_label": "'Rajdhani', sans-serif",
        "primary": "#00D4FF",
        "secondary": "#7B2FBE",
        "accent": "#E0E0FF",
        "background": "#050510",
        "background_gradient": "linear-gradient(135deg, #050510 0%, #0a0a1f 50%, #0f0f2a 100%)",
        "card_bg": "rgba(15, 15, 35, 0.7)",
        "text": "#E8E8F0",
        "text_muted": "#8888AA",
        "glow": "0 0 30px rgba(0, 212, 255, 0.3)",
        "border": "rgba(0, 212, 255, 0.15)"
    },
    "midnight": {
        "name": "Midnight Purple",
        "font_heading": "'Orbitron', sans-serif",
        "font_body": "'Inter', -apple-system, sans-serif",
        "font_label": "'Rajdhani', sans-serif",
        "primary": "#9B59B6",
        "secondary": "#3498DB",
        "accent": "#E74C3C",
        "background": "#1a1a2e",
        "background_gradient": "linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #1a1a2e 100%)",
        "card_bg": "rgba(30, 30, 60, 0.8)",
        "text": "#ECF0F1",
        "text_muted": "#8899AA",
        "glow": "0 0 30px rgba(155, 89, 182, 0.4)",
        "border": "rgba(155, 89, 182, 0.2)"
    },
    "glass": {
        "name": "AI White Glass",
        "font_heading": "'Orbitron', sans-serif",
        "font_body": "'Inter', -apple-system, sans-serif",
        "font_label": "'Rajdhani', sans-serif",
        "primary": "#007AFF",
        "secondary": "#5856D6",
        "accent": "#34C759",
        "background": "rgba(0, 0, 0, 0.2)",
        "background_gradient": "linear-gradient(135deg, rgba(255,255,255,0.05) 0%, rgba(0,0,0,0.1) 50%, rgba(0,0,0,0.2) 100%)",
        "card_bg": "rgba(255, 255, 255, 0.08)",
        "text": "#FFFFFF",
        "text_muted": "rgba(255,255,255,0.6)",
        "glow": "0 0 30px rgba(0, 122, 255, 0.3)",
        "border": "rgba(255, 255, 255, 0.1)"
    },
    "synthwave": {
        "name": "Outrun Synthwave",
        "font_heading": "'Orbitron', sans-serif",
        "font_body": "'Inter', -apple-system, sans-serif",
        "font_label": "'Rajdhani', sans-serif",
        "primary": "#FF007F",
        "secondary": "#FF8C00",
        "accent": "#00F0FF",
        "background": "#0D0221",
        "background_gradient": "linear-gradient(135deg, #0D0221 0%, #261447 50%, #0D0221 100%)",
        "card_bg": "rgba(38, 20, 71, 0.6)",
        "text": "#F5D4FF",
        "text_muted": "#A882C7",
        "glow": "0 0 30px rgba(255, 0, 127, 0.5)",
        "border": "rgba(255, 0, 127, 0.3)"
    },
    "obsidian": {
        "name": "Obsidian Gold",
        "font_heading": "'Orbitron', sans-serif",
        "font_body": "'Inter', -apple-system, sans-serif",
        "font_label": "'Rajdhani', sans-serif",
        "primary": "#D4AF37",
        "secondary": "#F3E5AB",
        "accent": "#FFF5C3",
        "background": "#050505",
        "background_gradient": "linear-gradient(135deg, #050505 0%, #121212 50%, #0a0a0a 100%)",
        "card_bg": "rgba(20, 20, 20, 0.8)",
        "text": "#E8E8E8",
        "text_muted": "#8A8A8A",
        "glow": "0 0 25px rgba(212, 175, 55, 0.25)",
        "border": "rgba(212, 175, 55, 0.2)"
    },
    "quantum": {
        "name": "Quantum Silver",
        "font_heading": "'Orbitron', sans-serif",
        "font_body": "'Inter', -apple-system, sans-serif",
        "font_label": "'Rajdhani', sans-serif",
        "primary": "#E0E5EC",
        "secondary": "#A3B1C6",
        "accent": "#FFFFFF",
        "background": "#1A1F26",
        "background_gradient": "linear-gradient(135deg, #1A1F26 0%, #242B35 50%, #1A1F26 100%)",
        "card_bg": "rgba(43, 50, 60, 0.7)",
        "text": "#FFFFFF",
        "text_muted": "#A3B1C6",
        "glow": "0 0 30px rgba(224, 229, 236, 0.3)",
        "border": "rgba(224, 229, 236, 0.15)"
    },
    "crimson": {
        "name": "Crimson Forge",
        "font_heading": "'Orbitron', sans-serif",
        "font_body": "'Inter', -apple-system, sans-serif",
        "font_label": "'Rajdhani', sans-serif",
        "primary": "#FF2A2A",
        "secondary": "#800000",
        "accent": "#FF6666",
        "background": "#0F0000",
        "background_gradient": "linear-gradient(135deg, #0F0000 0%, #260000 50%, #0a0000 100%)",
        "card_bg": "rgba(40, 5, 5, 0.8)",
        "text": "#FFE6E6",
        "text_muted": "#CC8080",
        "glow": "0 0 40px rgba(255, 42, 42, 0.4)",
        "border": "rgba(255, 42, 42, 0.2)"
    }
}


def get_theme_css(theme_name):
    theme = THEMES.get(theme_name, THEMES["holographic"])
    
    return f"""
    <style data-theme="{theme_name}">
        :root {{
            --theme-primary: {theme['primary']};
            --theme-secondary: {theme['secondary']};
            --theme-accent: {theme['accent']};
            --theme-bg: {theme['background']};
            --theme-bg-gradient: {theme['background_gradient']};
            --theme-card: {theme['card_bg']};
            --theme-text: {theme['text']};
            --theme-text-muted: {theme['text_muted']};
            --theme-glow: {theme['glow']};
            --theme-border: {theme['border']};
            --theme-font-heading: {theme.get('font_heading', 'sans-serif')};
            --theme-font-body: {theme.get('font_body', 'sans-serif')};
            --theme-font-label: {theme.get('font_label', 'sans-serif')};
        }}
        
        .stApp {{
            background: {theme['background_gradient']} !important;
        }}
        
        .glass-card {{
            background: {theme['card_bg']};
            border-color: {theme['border']};
        }}
        
        .neuro-title-large,
        .neuro-title {{
            background: linear-gradient(135deg, {theme['primary']}, {theme['secondary']});
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }}
        
        .kpi-value {{
            color: {theme['primary']};
        }}
        
        .neuro-btn {{
            background: linear-gradient(135deg, {theme['primary']}, {theme['secondary']});
            box-shadow: {theme['glow']};
        }}
        
        .neuro-btn-outline {{
            border-color: {theme['primary']};
            color: {theme['primary']} !important;
        }}
        
        .particle {{
            background: {theme['primary']};
        }}
        
        .neuro-bg::before {{
            background: 
                radial-gradient(ellipse at 20% 20%, {theme['primary']}15 0%, transparent 50%),
                radial-gradient(ellipse at 80% 80%, {theme['secondary']}15 0%, transparent 50%);
        }}
    </style>
    """


def get_all_themes_css():
    css = ""
    for theme_name in THEMES:
        css += get_theme_css(theme_name)
    return css


def render_theme_selector():
    """Render theme selection UI in the sidebar."""
    options = list(THEMES.keys())
    current = st.session_state.get("theme", "cyberpunk")
    current_idx = options.index(current) if current in options else 0
    
    col1, col2 = st.columns([3, 1])
    with col1:
        selected = st.selectbox(
            "🎨 Theme",
            options,
            index=current_idx,
            format_func=lambda x: THEMES[x]["name"],
            key="theme_selector"
        )
    with col2:
        st.markdown("<div style='height: 30px;'></div>", unsafe_allow_html=True)
        if st.button("🎲 Random", key="random_theme"):
            idx = random.randint(0, len(options) - 1)
            st.session_state["theme"] = options[idx]
            st.session_state["theme_select"] = options[idx]
            st.rerun()
    
    return selected


def apply_theme_transition():
    return """
    <script>
        function applyThemeTransition() {
            const cards = document.querySelectorAll('.glass-card, .neon-card, .kpi-card');
            cards.forEach(card => {
                card.style.transition = 'all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275)';
            });
        }
        
        window.addEventListener('load', applyThemeTransition);
    </script>
    """