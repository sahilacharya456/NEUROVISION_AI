"""
NeuroVision AI - Main Application
Futuristic Real Estate Intelligence & Prediction Platform
"""

import textwrap

import streamlit as st
import pandas as pd
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from neurovision_ai.app.config import AppConfig
from neurovision_ai.app.session import SessionManager
from neurovision_ai.utils.logger import logger
from neurovision_ai.utils.validators import infer_problem_type, validate_dataframe
from neurovision_ai.components.upload import DataUploader, discover_datasets
from neurovision_ai.dashboards.overview import OverviewDashboard
from neurovision_ai.dashboards.eda_dashboard import EDADashboard
from neurovision_ai.dashboards.model_dashboard import ModelDashboard
from neurovision_ai.dashboards.insights_dashboard import InsightsDashboard
from neurovision_ai.components.preprocessing import PreprocessingPipeline
from neurovision_ai.components.encoding import EncodingSystem
from neurovision_ai.components.feature_engineering import FeatureEngineeringLab

from neurovision_ai.frontend import (
    get_all_css, get_base_css, get_animation_css,
    glass_card, neon_card, render_kpi_row, section_header,
    hero_section, landing_page, feature_card, render_dropzone,
    alert_box, chart_container, loading_spinner, render_theme_switcher,
    render_particles, render_features, render_dataframe_styled,
    THEMES, get_theme_css, render_theme_selector, apply_theme_transition
)
from neurovision_ai.frontend.animations import get_enhanced_js, get_additional_css

config = AppConfig()
session = SessionManager()

def _get_data(fallback=None):
    """Safely get session data, avoiding DataFrame truthiness bug."""
    d = session.state.data
    return d if d is not None else fallback


def apply_futuristic_css(theme: str = "cyberpunk") -> None:
    """Inject all futuristic CSS, animations, and theme variables."""
    st.markdown(textwrap.dedent(get_base_css()), unsafe_allow_html=True)
    st.markdown(textwrap.dedent(get_animation_css()), unsafe_allow_html=True)
    st.markdown(textwrap.dedent(get_additional_css()), unsafe_allow_html=True)
    st.markdown(textwrap.dedent(get_theme_css(theme)), unsafe_allow_html=True)
    st.markdown(textwrap.dedent(get_enhanced_js()), unsafe_allow_html=True)
    
    st.markdown("""
<style>
.block-container { 
    padding-top: 1.5rem !important; 
    padding-bottom: 1.5rem !important; 
    animation: fadeInUp 0.8s cubic-bezier(0.175, 0.885, 0.32, 1) both;
}
#MainMenu, footer, .stDeployButton { display: none !important; }
header[data-testid="stHeader"] { background: transparent !important; }

section[data-testid="stSidebar"] {
background: linear-gradient(180deg, rgba(5,5,16,0.98), rgba(10,10,30,0.98)) !important;
border-right: 1px solid rgba(255,255,255,0.08) !important;
}
section[data-testid="stSidebar"] .stRadio > div { gap: 4px; }
section[data-testid="stSidebar"] .stRadio label {
padding: 10px 16px !important;
border-radius: 12px !important;
background: transparent !important;
border: 1px solid transparent !important;
transition: all 0.3s ease !important;
color: #8888AA !important;
}
section[data-testid="stSidebar"] .stRadio label:hover {
background: rgba(0,212,255,0.08) !important;
color: var(--neuro-primary,#00D4FF) !important;
}
section[data-testid="stSidebar"] .stRadio [data-testid="baseButton-secondary"] {
border: none !important;
}
section[data-testid="stSidebar"] .stRadio input:checked + div + div {
background: linear-gradient(135deg, rgba(0,212,255,0.15), rgba(123,47,190,0.15)) !important;
border: 1px solid rgba(0,212,255,0.2) !important;
border-radius: 12px !important;
color: var(--neuro-primary,#00D4FF) !important;
}

[data-testid="stMetric"] {
background: var(--neuro-bg-card, rgba(15,15,35,0.7)) !important;
border: 1px solid var(--neuro-border, rgba(255,255,255,0.08)) !important;
border-radius: 16px !important;
padding: 20px !important;
}

[data-testid="stDataFrame"] {
background: var(--neuro-bg-card, rgba(15,15,35,0.7)) !important;
border: 1px solid var(--neuro-border, rgba(255,255,255,0.08)) !important;
border-radius: 16px !important;
}

.stButton > button {
background: linear-gradient(135deg, var(--neuro-primary,#00D4FF), var(--neuro-secondary,#7B2FBE)) !important;
color: white !important; border: none !important;
border-radius: 12px !important; padding: 12px 24px !important;
font-weight: 600 !important; transition: all 0.3s ease !important;
}
.stButton > button:hover {
transform: translateY(-2px);
box-shadow: 0 8px 25px rgba(0,212,255,0.4) !important;
}

.stTextInput > div > div > input,
.stNumberInput > div > div > input,
.stSelectbox > div > div > div,
.stTextArea > div > div > textarea {
background: rgba(255,255,255,0.03) !important;
border: 1px solid rgba(255,255,255,0.1) !important;
border-radius: 12px !important; color: #E8E8F0 !important;
}
.stTextInput > div > div > input:focus,
.stSelectbox > div > div > div:focus-within {
border-color: var(--neuro-primary,#00D4FF) !important;
box-shadow: 0 0 20px rgba(0,212,255,0.2) !important;
}

.stTabs [data-baseweb="tab"] {
background: rgba(26,26,46,0.6) !important;
border-radius: 10px 10px 0 0 !important;
padding: 12px 20px !important; color: #8888AA !important;
border: 1px solid rgba(255,255,255,0.05) !important;
}
.stTabs [aria-selected="true"] {
background: linear-gradient(135deg, rgba(0,212,255,0.15), rgba(123,47,190,0.15)) !important;
border-bottom: 2px solid var(--neuro-primary,#00D4FF) !important;
color: var(--neuro-primary,#00D4FF) !important;
}

.streamlit-expanderHeader {
background: rgba(26,26,46,0.6) !important;
border-radius: 12px !important;
border: 1px solid rgba(255,255,255,0.05) !important;
color: #E8E8F0 !important;
}

.stProgress > div > div > div {
background: linear-gradient(90deg, var(--neuro-primary,#00D4FF), var(--neuro-secondary,#7B2FBE), #00FF88) !important;
}

.stAlert { border-radius: 12px !important; background: rgba(26,26,46,0.9) !important; border: 1px solid rgba(255,255,255,0.08) !important; }
hr { border-color: rgba(255,255,255,0.08) !important; }

[data-testid="stFileUploader"] {
border: 2px dashed rgba(0,212,255,0.3) !important;
border-radius: 20px !important; padding: 20px !important;
}
[data-testid="stFileUploader"]:hover {
border-color: var(--neuro-primary,#00D4FF) !important;
background: rgba(0,212,255,0.05) !important;
}

.stSpinner > div { border-color: rgba(0,212,255,0.2) !important; border-top-color: var(--neuro-primary,#00D4FF) !important; }

[data-testid="stCheckbox"] input:checked + div {
background: linear-gradient(135deg, var(--neuro-primary,#00D4FF), var(--neuro-secondary,#7B2FBE)) !important;
}

[data-testid="stMultiSelect"] [data-baseweb="select"] > div {
background: rgba(255,255,255,0.03) !important;
border-color: rgba(255,255,255,0.1) !important;
}

.stInfo { background: rgba(0,212,255,0.1) !important; border: 1px solid rgba(0,212,255,0.3) !important; border-radius: 12px !important; }
.stSuccess { background: rgba(0,255,136,0.1) !important; border: 1px solid rgba(0,255,136,0.3) !important; border-radius: 12px !important; }
.stWarning { background: rgba(255,107,107,0.1) !important; border: 1px solid rgba(255,107,107,0.3) !important; border-radius: 12px !important; }
.stError { background: rgba(255,0,100,0.1) !important; border: 1px solid rgba(255,0,100,0.3) !important; border-radius: 12px !important; }
</style>
""", unsafe_allow_html=True)


def render_custom_header():
    st.markdown("""
<div style="text-align: center; padding: 20px 0 30px 0; position: relative;">
<div style="position:absolute;top:0;left:0;right:0;height:2px;background:linear-gradient(90deg,transparent,#00D4FF,#7B2FBE,#00FF88,transparent);background-size:200% auto;animation:gradientText 3s linear infinite;"></div>
<div style="display: flex; align-items: center; justify-content: center; gap: 16px;">
<div style="width: 60px; height: 60px; background: linear-gradient(135deg, #00D4FF, #7B2FBE); border-radius: 18px; display: flex; align-items: center; justify-content: center; font-size: 32px; box-shadow: 0 0 40px rgba(0, 212, 255, 0.4); animation: float 3s ease-in-out infinite;">
🧠
</div>
<div>
<h1 style="font-family: var(--theme-font-heading, 'Orbitron', sans-serif); font-size: 42px; font-weight: 800; background: linear-gradient(135deg, #FFFFFF 0%, #00D4FF 50%, #7B2FBE 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin: 0;">
NeuroVision AI
</h1>
<p style="font-family: var(--theme-font-label, 'Rajdhani', sans-serif); color: #8888AA; font-size: 16px; margin: 4px 0 0 0; letter-spacing: 1px; font-weight: 500;">
Futuristic Real Estate Intelligence & Prediction Platform
</p>
</div>
</div>

<div style="display: flex; gap: 12px; justify-content: center; margin-top: 20px;">
<span class="neuro-chip" style="animation: fadeInUp 0.5s ease-out 0.1s both;">🚀 Next-Gen ML</span>
<span class="neuro-chip" style="animation: fadeInUp 0.5s ease-out 0.2s both;">📊 Advanced Analytics</span>
<span class="neuro-chip" style="animation: fadeInUp 0.5s ease-out 0.3s both;">🧠 AI-Powered</span>
</div>
</div>
""", unsafe_allow_html=True)


def render_sidebar():
    with st.sidebar:
        st.markdown("""
<div style="text-align: center; padding: 20px 0;">
<div style="width: 70px; height: 70px; background: linear-gradient(135deg, #00D4FF, #7B2FBE); border-radius: 20px; display: flex; align-items: center; justify-content: center; font-size: 36px; margin: 0 auto 16px auto; box-shadow: 0 0 50px rgba(0, 212, 255, 0.5);">
🧠
</div>
<h2 style="font-family: var(--theme-font-heading, 'Orbitron', sans-serif); font-size: 24px; font-weight: 700; background: linear-gradient(135deg, #00D4FF, #7B2FBE); -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin: 0;">
NeuroVision
</h2>
<p style="font-family: var(--theme-font-label, 'Rajdhani', sans-serif); color: #8888AA; font-size: 13px; margin-top: 4px; text-transform: uppercase; letter-spacing: 1px;">AI Analytics Platform</p>
</div>
""", unsafe_allow_html=True)
        
        st.markdown("<hr style='margin: 20px 0;'>", unsafe_allow_html=True)
        
        nav_items = {
            "home": "🏠 Home",
            "overview": "📊 Dataset Overview",
            "eda": "🔬 EDA & Statistics",
            "preprocessing": "🧹 Preprocessing",
            "encoding": "🔤 Encoding",
            "features": "🧪 Feature Engineering",
            "training": "🤖 ML Training",
            "insights": "💡 AI Insights",
        }
        
        current_page = st.session_state.get("current_page", "home")
        current_index = list(nav_items.keys()).index(current_page) if current_page in nav_items else 0
        
        selected = st.radio(
            "Navigation",
            list(nav_items.values()),
            index=current_index,
            key="nav_radio",
            label_visibility="collapsed",
        )
        
        selected_key = list(nav_items.keys())[list(nav_items.values()).index(selected)]
        if selected_key != current_page:
            st.session_state["current_page"] = selected_key
            st.rerun()
        
        st.markdown("<hr style='margin: 20px 0;'>", unsafe_allow_html=True)
        
        selected_theme = render_theme_selector()
        if selected_theme != st.session_state.get("theme", "cyberpunk"):
            st.session_state["theme"] = selected_theme
            st.rerun()
        
        if st.button("🔄 Reset Session", use_container_width=True, type="secondary"):
            session.reset()
            st.rerun()
        
        st.markdown(f"""
        <div style="text-align: center; padding: 20px; color: #8888AA; font-size: 12px; font-family: var(--theme-font-label, 'Rajdhani', sans-serif);">
            <p>NeuroVision AI v{config.version}</p>
            <p>Powered by Shanzay and C&O</p>
        </div>
        """, unsafe_allow_html=True)


def render_home():
    st.markdown("""
<div class="hero-section" style="min-height: auto; padding: 40px 20px;">
<div class="hero-glow" style="width: 400px; height: 400px;"></div>

<div style="margin-bottom: 16px;" class="stagger-1">
<span class="neuro-chip">✨ AI-Powered Analytics</span>
</div>

<h1 class="neuro-title-large stagger-2" style="font-size: 56px;">
Welcome to NeuroVision
</h1>

<p class="neuro-subtitle stagger-3" style="max-width: 700px; margin-top: 20px; font-size: 18px;">
Experience the future of machine learning analytics. Upload your real estate 
dataset and discover powerful insights with our advanced AI-powered platform.
</p>

<div style="display: flex; gap: 16px; justify-content: center; margin-top: 40px; flex-wrap: wrap;" class="stagger-4">
<div class="glass-card" style="padding: 24px 32px; text-align: center;">
<div style="font-size: 36px;">📊</div>
<div style="font-size: 24px; font-weight: 700; color: #00D4FF; margin-top: 8px;">10+</div>
<div style="color: #8888AA; font-size: 13px; font-family: var(--theme-font-label, 'Rajdhani', sans-serif); text-transform: uppercase; letter-spacing: 1px;">ML Models</div>
</div>
<div class="glass-card" style="padding: 24px 32px; text-align: center;">
<div style="font-size: 36px;">🎯</div>
<div style="font-size: 24px; font-weight: 700; color: #7B2FBE; margin-top: 8px;">99%</div>
<div style="color: #8888AA; font-size: 13px; font-family: var(--theme-font-label, 'Rajdhani', sans-serif); text-transform: uppercase; letter-spacing: 1px;">Accuracy</div>
</div>
<div class="glass-card" style="padding: 24px 32px; text-align: center;">
<div style="font-size: 36px;">⚡</div>
<div style="font-size: 24px; font-weight: 700; color: #00FF88; margin-top: 8px;">∞</div>
<div style="color: #8888AA; font-size: 13px; font-family: var(--theme-font-label, 'Rajdhani', sans-serif); text-transform: uppercase; letter-spacing: 1px;">Possibilities</div>
</div>
</div>
</div>
""", unsafe_allow_html=True)
    
    section_header("Platform Features", "🚀", "Everything you need for ML analytics")
    render_features()
    
    st.markdown("<hr style='margin: 40px 0;'>", unsafe_allow_html=True)
    
    section_header("Get Started", "📁", "Load your dataset to begin")
    
    discovered = discover_datasets()
    
    col1, col2 = st.columns([3, 1])
    with col1:
        if discovered:
            options = {f"{d['name']} ({d['folder']})": d["path"] for d in discovered}
            selected = st.selectbox("Choose a pre-loaded dataset", list(options.keys()), key="home_dataset_select")
        else:
            selected = None
            st.info("No pre-loaded datasets available")
    
    with col2:
        st.markdown("<div style='height: 30px;'></div>", unsafe_allow_html=True)
        if selected and st.button("📥 Load Dataset", type="primary", use_container_width=True):
            path = options[selected]
            try:
                df = pd.read_csv(path)
                session.state.data = df
                alert_box(f"✅ {selected} loaded ({df.shape[0]:,} rows × {df.shape[1]:,} cols)", "success")
                st.session_state["current_page"] = "overview"
                st.rerun()
            except Exception as e:
                alert_box(f"Error: {str(e)}", "error")
    
    st.markdown("<hr style='margin: 40px 0;'>", unsafe_allow_html=True)
    
    st.markdown("""
<div style="text-align: center;">
<h3 style="color: #E8E8F0; font-size: 20px; margin-bottom: 20px; font-family: var(--theme-font-heading, 'Orbitron', sans-serif);">Or upload your own file</h3>
</div>
""", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        uploaded = st.file_uploader("Upload dataset (CSV)", type=["csv"], key="home_upload")
        
        if uploaded is not None:
            try:
                df = pd.read_csv(uploaded)
                session.state.data = df
                alert_box(f"✅ Dataset loaded: {uploaded.name} ({df.shape[0]:,} rows × {df.shape[1]:,} cols)", "success")
                st.session_state["current_page"] = "overview"
                st.rerun()
            except Exception as e:
                alert_box(f"Error loading dataset: {str(e)}", "error")


def render_pipeline():
    df = session.state.data
    if df is None:
        alert_box("Please upload a dataset first to continue with analysis.", "warning", "⚠️")
        
        st.markdown("<div style='text-align: center; padding: 60px 20px;'>", unsafe_allow_html=True)
        
        from neurovision_ai.components.upload import discover_datasets
        discovered = discover_datasets()
        
        if discovered:
            options = {f"{d['name']} ({d['folder']})": d["path"] for d in discovered}
            selected = st.selectbox("Or choose a pre-loaded dataset", list(options.keys()), key="empty_dataset_select")
            
            if st.button("📥 Load Dataset", type="primary"):
                path = options[selected]
                try:
                    df = pd.read_csv(path)
                    session.state.data = df
                    st.session_state["current_page"] = "overview"
                    st.rerun()
                except Exception as e:
                    alert_box(f"Error: {str(e)}", "error")
        
        st.markdown("</div>", unsafe_allow_html=True)
        return
    
    current_page = st.session_state.get("current_page", "overview")
    current_df = _get_data(df)
    
    if current_page == "overview":
        OverviewDashboard(current_df).render()
    elif current_page == "eda":
        EDADashboard(current_df).render()
    elif current_page == "preprocessing":
        pipeline = PreprocessingPipeline(current_df)
        result = pipeline.render()
        if result is not None:
            session.state.preprocessed_data = result
            session.state.data = result
            alert_box("✅ Preprocessed data saved to session", "success")
            session.add_to_history("preprocessing", {"shape_before": current_df.shape, "shape_after": result.shape})
    elif current_page == "encoding":
        encoder = EncodingSystem(current_df)
        result = encoder.render()
        if result is not None:
            session.state.encoded_data = result
            session.state.data = result
            alert_box("✅ Encoded data saved to session", "success")
            session.add_to_history("encoding", {"shape": result.shape})
    elif current_page == "features":
        target = st.selectbox("Select target column for feature selection", ["None"] + current_df.columns.tolist(), key="feat_target_select")
        target = None if target == "None" else target
        engineer = FeatureEngineeringLab(current_df, target)
        result = engineer.render()
        if result is not None:
            session.state.engineered_data = result
            session.state.data = result
            if target:
                session.state.target_column = target
            alert_box("✅ Engineered features saved to session", "success")
            session.add_to_history("feature_engineering", {"shape": result.shape})
    elif current_page == "training":
        cat_cols = current_df.select_dtypes(include=["object", "category"]).columns.tolist()
        if cat_cols:
            alert_box(f"⚠️ {len(cat_cols)} categorical columns detected. Please encode them first in the Encoding tab.", "warning")
        target = st.selectbox("Select target column for prediction", current_df.columns.tolist(), key="train_target_select")
        if target:
            session.state.target_column = target
            ModelDashboard(current_df, target).render()
    elif current_page == "insights":
        target = session.state.target_column
        InsightsDashboard(current_df, target).render()


def auto_load_dataset():
    if session.state.data is not None:
        return
    from neurovision_ai.components.upload import discover_datasets
    datasets = discover_datasets()
    main_dataset = None
    for d in datasets:
        if "train" in d["name"].lower():
            main_dataset = d
            break
    if main_dataset is None and datasets:
        main_dataset = datasets[0]
    if main_dataset:
        try:
            df = pd.read_csv(main_dataset["path"])
            from neurovision_ai.utils.helpers import memory_optimize
            df = memory_optimize(df)
            session.state.data = df
            logger.info(f"Auto-loaded dataset: {main_dataset['name']} ({df.shape})")
        except Exception as e:
            logger.warning(f"Auto-load failed: {e}")


def main():
    st.set_page_config(
        page_title="NeuroVision AI",
        page_icon="🧠",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    if "theme" not in st.session_state:
        st.session_state["theme"] = "cyberpunk"
    if "current_page" not in st.session_state:
        st.session_state["current_page"] = "home"
    
    apply_futuristic_css(st.session_state["theme"])
    
    st.markdown('<div class="neuro-bg"><div class="cubic-grid"></div><div class="matrix-overlay"></div></div><div class="aurora"></div>', unsafe_allow_html=True)
    
    auto_load_dataset()
    
    render_sidebar()
    render_custom_header()
    
    if st.session_state["current_page"] == "home":
        render_home()
    else:
        render_pipeline()
    
    logger.info(f"NeuroVision AI started - page: {st.session_state['current_page']}, theme: {st.session_state['theme']}")


if __name__ == "__main__":
    main()
