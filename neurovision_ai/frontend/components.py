"""
NeuroVision AI - Futuristic UI Components
Premium frontend components for the AI analytics platform
"""

import streamlit as st
import hashlib


def generate_id(prefix=""):
    return hashlib.md5(str(hash(prefix)).encode()).hexdigest()[:8]


def render_particles():
    particles_html = """
    <div class="particles-container" id="particles">
        <script>
            function createParticles() {
                const container = document.getElementById('particles');
                if (!container) return;
                
                for (let i = 0; i < 30; i++) {
                    const particle = document.createElement('div');
                    particle.className = 'particle';
                    particle.style.left = Math.random() * 100 + '%';
                    particle.style.animationDelay = Math.random() * 20 + 's';
                    particle.style.animationDuration = (15 + Math.random() * 10) + 's';
                    
                    const colors = ['#00D4FF', '#7B2FBE', '#00FF88', '#FF6B6B'];
                    particle.style.background = colors[Math.floor(Math.random() * colors.length)];
                    
                    container.appendChild(particle);
                }
            }
            createParticles();
        </script>
    </div>
    """
    st.markdown(particles_html, unsafe_allow_html=True)


def glass_card(title="", content="", icon="", children=None, class_name=""):
    card_id = generate_id("glass")
    html = f"""
    <div class="glass-card {class_name}" id="{card_id}">
        {f'<div class="card-icon">{icon}</div>' if icon else ''}
        {f'<h3 class="card-title">{title}</h3>' if title else ''}
        {f'<p class="card-content">{content}</p>' if content else ''}
        {children or ''}
    </div>
    """
    return st.markdown(html, unsafe_allow_html=True)


def neon_card(title="", content="", icon="", children=None, class_name=""):
    card_id = generate_id("neon")
    html = f"""
    <div class="neon-card {class_name}" id="{card_id}">
        {f'<div class="card-icon">{icon}</div>' if icon else ''}
        {f'<h3 class="card-title">{title}</h3>' if title else ''}
        {f'<p class="card-content">{content}</p>' if content else ''}
        {children or ''}
    </div>
    """
    return st.markdown(html, unsafe_allow_html=True)


def neuro_button(label, icon="", key=None, variant="primary", use_container_width=False):
    btn_class = "neuro-btn" if variant == "primary" else "neuro-btn-outline"
    
    if use_container_width:
        btn_class += " full-width"
    
    if key:
        return st.button(f"{icon} {label}" if icon else label, key=key, help=None)
    else:
        btn_id = generate_id(label)
        return st.button(f"{icon} {label}" if icon else label, key=btn_id, help=None)


def kpi_card(value, label, change="", icon="", animate=True):
    change_class = "positive" if change.startswith("+") else "negative" if change.startswith("-") else ""
    
    html = f"""
    <div class="kpi-card" data-animate="{animate}">
        {f'<div class="kpi-icon">{icon}</div>' if icon else ''}
        <div class="kpi-value" data-value="{value}">{value}</div>
        <div class="kpi-label">{label}</div>
        {f'<div class="kpi-change {change_class}">{change}</div>' if change else ''}
    </div>
    """
    return st.markdown(html, unsafe_allow_html=True)


def render_kpi_row(kpis):
    html = '<div class="kpi-container">'
    for kpi in kpis:
        change = kpi.get("change", "")
        change_class = "positive" if change.startswith("+") else "negative" if change.startswith("-") else ""
        html += f"""
        <div class="kpi-card">
            {f'<div class="kpi-icon">{kpi.get("icon", "")}</div>' if kpi.get("icon") else ''}
            <div class="kpi-value">{kpi["value"]}</div>
            <div class="kpi-label">{kpi["label"]}</div>
            {f'<div class="kpi-change {change_class}">{change}</div>' if change else ''}
        </div>
        """
    html += '</div>'
    return st.markdown(html, unsafe_allow_html=True)


def section_header(title, icon="", subtitle=""):
    html = f"""
    <div class="section-header">
        {f'<div class="section-icon">{icon}</div>' if icon else ''}
        <div>
            <h2 class="section-title">{title}</h2>
            {f'<p class="section-subtitle">{subtitle}</p>' if subtitle else ''}
        </div>
    </div>
    """
    return st.markdown(html, unsafe_allow_html=True)


def render_nav_item(label, icon, page_key, active=False, badge=""):
    active_class = "active" if active else ""
    badge_html = f'<span class="nav-badge">{badge}</span>' if badge else ""
    
    html = f"""
    <div class="nav-item {active_class}" data-page="{page_key}">
        <span class="nav-icon">{icon}</span>
        <span>{label}</span>
        {badge_html}
    </div>
    """
    return st.markdown(html, unsafe_allow_html=True)


def render_sidebar(nav_items, active_page, on_page_change):
    with st.sidebar:
        st.markdown("""
<div class="neuro-sidebar">
<div class="sidebar-logo">
<div class="logo-icon">🧠</div>
<div class="logo-text">NeuroVision</div>
</div>

<div class="nav-section">
<div class="nav-section-title">Main</div>
</div>
""", unsafe_allow_html=True)
        
        for item in nav_items:
            if st.button(
                f"{item['icon']} {item['label']}",
                key=f"nav_{item['key']}",
                use_container_width=True,
            ):
                on_page_change(item['key'])
        
        st.markdown("</div>", unsafe_allow_html=True)


def hero_section(title, subtitle, cta_buttons=None):
    html = f"""
    <div class="hero-section">
        <div class="hero-glow"></div>
        
        <h1 class="neuro-title-large animate-fade-in">{title}</h1>
        
        <p class="neuro-subtitle animate-fade-in stagger-1" style="margin-top: 24px; max-width: 600px;">
            {subtitle}
        </p>
        
        {''.join([f'<button class="neuro-btn" style="margin: 16px 8px;">{btn}</button>' for btn in (cta_buttons or [])]) if cta_buttons else ''}
        
        <div class="float-animation" style="margin-top: 60px;">
            <div class="orbit-container">
                <div class="orbit-ring"></div>
                <div class="orbit-dot"></div>
                <div class="orbit-center">🧠</div>
            </div>
        </div>
    </div>
    """
    return st.markdown(html, unsafe_allow_html=True)


def landing_page():
    st.markdown("""
<div class="hero-section">
<div class="hero-glow"></div>

<div style="margin-bottom: 20px;">
<span class="neuro-chip">✨ AI-Powered Analytics</span>
</div>

<h1 class="neuro-title-large animate-fade-in">
NeuroVision AI
</h1>

<p class="neuro-subtitle animate-fade-in stagger-1" style="margin-top: 20px; max-width: 700px;">
Futuristic Real Estate Intelligence & Prediction Platform
<br><br>
Experience next-generation ML analytics with stunning visuals, 
intelligent insights, and cinematic interactions.
</p>

<div style="margin-top: 40px; display: flex; gap: 16px; justify-content: center; flex-wrap: wrap;">
<a href="#get-started">
<button class="neuro-btn" style="font-size: 16px; padding: 18px 36px;">
🚀 Launch Platform
</button>
</a>
<button class="neuro-btn-outline" style="font-size: 16px; padding: 16px 34px;">
🎥 Watch Demo
</button>
</div>

<div class="float-animation" style="margin-top: 80px;">
<div style="display: flex; gap: 40px; align-items: center;">
<div class="glass-card" style="padding: 30px; min-width: 200px;">
<div style="font-size: 42px; font-weight: 700; color: #00D4FF;">10+</div>
<div style="color: #8888AA; font-size: 14px; margin-top: 8px;">ML Models</div>
</div>
<div class="glass-card" style="padding: 30px; min-width: 200px;">
<div style="font-size: 42px; font-weight: 700; color: #7B2FBE;">99%</div>
<div style="color: #8888AA; font-size: 14px; margin-top: 8px;">Accuracy</div>
</div>
<div class="glass-card" style="padding: 30px; min-width: 200px;">
<div style="font-size: 42px; font-weight: 700; color: #00FF88;">∞</div>
<div style="color: #8888AA; font-size: 14px; margin-top: 8px;">Possibilities</div>
</div>
</div>
</div>

<div id="get-started" style="margin-top: 100px;">
<h2 class="neuro-heading" style="text-align: center; font-size: 32px; margin-bottom: 40px;">
Start Your Journey
</h2>
</div>
</div>
""", unsafe_allow_html=True)


def feature_card(icon, title, description):
    html = f"""
    <div class="glass-card" style="height: 100%;">
        <div style="font-size: 40px; margin-bottom: 16px;">{icon}</div>
        <h3 style="color: #E8E8F0; font-size: 20px; margin-bottom: 12px;">{title}</h3>
        <p style="color: #8888AA; font-size: 15px; line-height: 1.6;">{description}</p>
    </div>
    """
    return st.markdown(html, unsafe_allow_html=True)


def render_features():
    features = [
        ("📊", "Advanced EDA", "Interactive visualizations, statistical analysis, and intelligent outlier detection with real-time insights."),
        ("🧹", "Smart Preprocessing", "Automated missing value handling, scaling strategies, and intelligent feature engineering."),
        ("🤖", "ML Models", "Linear/Logistic Regression, Decision Trees, Random Forest, XGBoost, LightGBM, SVM, and neural networks."),
        ("🏆", "Benchmarking", "Comprehensive model comparison with detailed metrics, cross-validation, and visual analytics."),
        ("🧬", "PCA Analysis", "2D and 3D dimensionality reduction with explained variance analysis and feature importance."),
        ("🧠", "AI Insights", "Automatic insights generation, trend analysis, feature importance, and model interpretation."),
    ]
    
    cols = st.columns(3)
    for i, (icon, title, desc) in enumerate(features):
        with cols[i % 3]:
            feature_card(icon, title, desc)


def render_dropzone(key="dropzone"):
    html = """
    <div class="neuro-dropzone" id="dropzone-area">
        <div class="neuro-dropzone-icon">📁</div>
        <h3 style="color: #E8E8F0; margin-bottom: 8px;">Drop your dataset here</h3>
        <p style="color: #8888AA; font-size: 14px;">Supports CSV, Excel, JSON files</p>
    </div>
    """
    return st.markdown(html, unsafe_allow_html=True)


def alert_box(message, alert_type="info", icon=""):
    alert_class = f"neuro-alert neuro-alert-{alert_type}"
    icons = {"info": "ℹ️", "success": "✅", "warning": "⚠️", "error": "❌"}
    
    html = f"""
    <div class="{alert_class}">
        <span>{icon or icons.get(alert_type, 'ℹ️')}</span>
        <span>{message}</span>
    </div>
    """
    return st.markdown(html, unsafe_allow_html=True)


def chart_container(title, subtitle="", children=None):
    html = f"""
    <div class="chart-container">
        <div class="chart-header">
            <div>
                <h3 class="chart-title">{title}</h3>
                {f'<p style="color: #8888AA; font-size: 13px; margin-top: 4px;">{subtitle}</p>' if subtitle else ''}
            </div>
        </div>
        <div class="chart-content">
            {children or ''}
        </div>
    </div>
    """
    return st.markdown(html, unsafe_allow_html=True)


def loading_spinner(text="Analyzing..."):
    html = f"""
    <div style="display: flex; flex-direction: column; align-items: center; justify-content: center; padding: 60px;">
        <div class="neuro-spinner"></div>
        <p style="color: #8888AA; margin-top: 20px;">{text}</p>
        <div class="thinking-dots" style="margin-top: 16px;">
            <div class="thinking-dot"></div>
            <div class="thinking-dot"></div>
            <div class="thinking-dot"></div>
        </div>
    </div>
    """
    return st.markdown(html, unsafe_allow_html=True)


def render_theme_switcher():
    themes = [
        ("cyberpunk", "#00FFFF"),
        ("tesla", "#171A20"),
        ("matrix", "#00FF00"),
        ("holographic", "#00D4FF"),
        ("midnight", "#9B59B6"),
        ("glass", "#007AFF"),
    ]
    
    html = '<div class="theme-switcher">'
    for theme_name, color in themes:
        html += f'''
        <button class="theme-btn" 
                style="background: {color};" 
                data-theme="{theme_name}"
                title="{theme_name.title()} Theme"
                onclick="switchTheme('{theme_name}')">
        </button>
        '''
    html += '</div>'
    
    st.markdown(html, unsafe_allow_html=True)
    
    st.markdown("""
<script>
function switchTheme(themeName) {
console.log('Switching to theme:', themeName);
}
</script>
""", unsafe_allow_html=True)


def tab_navigation(tabs, active_tab, on_change):
    html = '<div class="neuro-tabs">'
    for i, tab in enumerate(tabs):
        active_class = "active" if tab == active_tab else ""
        html += f'''
        <div class="neuro-tab {active_class}" data-tab="{tab}" onclick="switchTab('{tab}')">
            {tab}
        </div>
        '''
    html += '</div>'
    
    st.markdown(html, unsafe_allow_html=True)
    
    st.markdown("""
<script>
function switchTab(tabName) {
const event = new CustomEvent('tabChange', { detail: tabName });
window.dispatchEvent(event);
}
</script>
""", unsafe_allow_html=True)


def progress_bar(progress, label=""):
    html = f"""
    <div class="neuro-progress">
        <div class="neuro-progress-bar" style="width: {progress * 100}%"></div>
    </div>
    {f'<p style="color: #8888AA; font-size: 13px; margin-top: 8px;">{label}</p>' if label else ''}
    """
    return st.markdown(html, unsafe_allow_html=True)


def chip_tag(label, color="#00D4FF"):
    html = f'''
    <span class="neuro-chip" style="--chip-color: {color};">
        {label}
    </span>
    '''
    return st.markdown(html, unsafe_allow_html=True)


def divider():
    return st.markdown('<div class="neuro-divider"></div>', unsafe_allow_html=True)


def render_dataframe_styled(df):
    st.dataframe(
        df,
        use_container_width=True,
        hide_index=False,
    )


def collapsible_section(title, content, expanded=False):
    with st.expander(title, expanded=expanded):
        return content


def render_animated_counter(end_value, prefix="", suffix=""):
    html = f"""
    <span class="counter-animated" data-end="{end_value}" data-prefix="{prefix}" data-suffix="{suffix}">
        {prefix}{end_value}{suffix}
    </span>
    
    <script>
        document.querySelectorAll('.counter-animated').forEach(el => {{
            const end = parseInt(el.dataset.end);
            const prefix = el.dataset.prefix || '';
            const suffix = el.dataset.suffix || '';
            let current = 0;
            const increment = end / 50;
            
            const timer = setInterval(() => {{
                current += increment;
                if (current >= end) {{
                    current = end;
                    clearInterval(timer);
                }}
                el.textContent = prefix + Math.floor(current) + suffix;
            }}, 30);
        }});
    </script>
    """
    return st.markdown(html, unsafe_allow_html=True)


def ai_thinking_indicator():
    html = """
    <div style="display: flex; align-items: center; gap: 12px; padding: 16px;">
        <div class="thinking-dots">
            <div class="thinking-dot"></div>
            <div class="thinking-dot"></div>
            <div class="thinking-dot"></div>
        </div>
        <span style="color: #8888AA;">AI is analyzing your data...</span>
    </div>
    """
    return st.markdown(html, unsafe_allow_html=True)


def dashboard_grid(items, columns=3):
    html = '<div class="dashboard-grid">'
    for item in items:
        html += f'<div class="glass-card">{item}</div>'
    html += '</div>'
    return st.markdown(html, unsafe_allow_html=True)