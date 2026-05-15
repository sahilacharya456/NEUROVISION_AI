"""
NeuroVision AI - Futuristic CSS Engine
Complete visual overhaul for Streamlit applications
"""

def get_base_css():
    return """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;500;600;700;800;900&family=Rajdhani:wght@300;400;500;600;700&family=Inter:wght@300;400;500;600;700;800&display=swap');

    :root {
        --neuro-primary: #00D4FF;
        --neuro-secondary: #7B2FBE;
        --neuro-accent: #00FF88;
        --neuro-warning: #FF6B6B;
        --neuro-bg-dark: #050510;
        --neuro-bg-card: rgba(15, 15, 35, 0.7);
        --neuro-glass: rgba(255, 255, 255, 0.03);
        --neuro-border: rgba(255, 255, 255, 0.08);
        --neuro-text: #E8E8F0;
        --neuro-text-muted: #8888AA;
        --neuro-glow: 0 0 30px rgba(0, 212, 255, 0.3);
        --neuro-glow-strong: 0 0 60px rgba(0, 212, 255, 0.5);
    }

    * {
        margin: 0;
        padding: 0;
        box-sizing: border-box;
    }

    html, body {
        font-family: var(--theme-font-body, 'Inter', -apple-system, BlinkMacSystemFont, sans-serif);
        background: var(--theme-bg, #050510) !important;
        color: var(--theme-text, #E8E8F0) !important;
        overflow-x: hidden;
    }

    /* Hide standard Streamlit elements */
    #MainMenu {visibility: hidden !important;}
    footer {visibility: hidden !important;}
    .stDeployButton {display: none !important;}
    header[data-testid="stHeader"] {background: transparent !important;}

    /* Remove all default Streamlit styling */
    .stApp {
        background: transparent !important;
        background-image: none !important;
    }

    /* Main container */
    .main-container {
        position: relative;
        min-height: 100vh;
        background: linear-gradient(135deg, #050510 0%, #0a0a1f 50%, #0f0f2a 100%);
    }

    /* Animated background */
    .neuro-bg {
        position: fixed;
        top: 0;
        left: 0;
        width: 100vw;
        height: 100vh;
        z-index: -1;
        overflow: hidden;
    }

    .neuro-bg::before {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: 
            radial-gradient(ellipse at 20% 20%, rgba(0, 212, 255, 0.08) 0%, transparent 50%),
            radial-gradient(ellipse at 80% 80%, rgba(123, 47, 190, 0.08) 0%, transparent 50%),
            radial-gradient(ellipse at 50% 50%, rgba(0, 255, 136, 0.03) 0%, transparent 40%);
        animation: bgPulse 15s ease-in-out infinite;
    }

    @keyframes bgPulse {
        0%, 100% { transform: scale(1) rotate(0deg); }
        50% { transform: scale(1.1) rotate(5deg); }
    }

    /* Isometric Cubic Grid */
    .cubic-grid {
        position: fixed;
        width: 300vw;
        height: 300vh;
        left: -100vw;
        top: -100vh;
        background-image: 
            linear-gradient(color-mix(in srgb, var(--theme-primary) 5%, transparent) 2px, transparent 2px),
            linear-gradient(90deg, color-mix(in srgb, var(--theme-secondary) 5%, transparent) 2px, transparent 2px),
            linear-gradient(color-mix(in srgb, var(--theme-primary) 2%, transparent) 1px, transparent 1px),
            linear-gradient(90deg, color-mix(in srgb, var(--theme-secondary) 2%, transparent) 1px, transparent 1px);
        background-size: 120px 120px, 120px 120px, 30px 30px, 30px 30px;
        transform: perspective(1000px) rotateX(60deg) rotateZ(45deg);
        z-index: -2;
        animation: cubicMove 40s linear infinite;
        transform-origin: center center;
    }

    @keyframes cubicMove {
        0% { transform: perspective(1000px) rotateX(60deg) rotateZ(45deg) translateY(0) translateX(0); }
        100% { transform: perspective(1000px) rotateX(60deg) rotateZ(45deg) translateY(120px) translateX(120px); }
    }

    /* Matrix Digital Rain Overlay */
    .matrix-overlay {
        position: fixed;
        inset: 0;
        z-index: -1;
        background: repeating-linear-gradient(
            0deg,
            color-mix(in srgb, var(--theme-accent) 4%, transparent) 0px,
            transparent 2px,
            transparent 15px
        );
        background-size: 100% 15px;
        opacity: 0.5;
        pointer-events: none;
        animation: matrixRain 20s linear infinite;
    }

    @keyframes matrixRain {
        0% { background-position: 0 0; }
        100% { background-position: 0 100vh; }
    }

    /* Floating particles */
    .particles-container {
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        z-index: -1;
        overflow: hidden;
        pointer-events: none;
    }

    .particle {
        position: absolute;
        width: 4px;
        height: 4px;
        background: var(--neuro-primary);
        border-radius: 50%;
        opacity: 0.3;
        animation: particleFloat 20s infinite;
    }

    @keyframes particleFloat {
        0%, 100% { 
            transform: translateY(100vh) rotate(0deg); 
            opacity: 0;
        }
        10% { opacity: 0.6; }
        90% { opacity: 0.6; }
        100% { 
            transform: translateY(-100vh) rotate(720deg); 
            opacity: 0;
        }
    }

    /* Glassmorphism cards */
    .glass-card {
        background: var(--neuro-bg-card);
        backdrop-filter: blur(24px);
        -webkit-backdrop-filter: blur(24px);
        border: 1px solid var(--neuro-border);
        border-radius: 20px;
        padding: 24px;
        position: relative;
        overflow: hidden;
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
    }

    .glass-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 3px;
        background: linear-gradient(90deg, transparent, var(--neuro-primary), var(--neuro-secondary), transparent);
        opacity: 0;
        transition: opacity 0.4s ease;
    }

    .glass-card::after {
        content: '';
        position: absolute;
        inset: 0;
        border-radius: 20px;
        background: radial-gradient(circle at var(--mouse-x, 50%) var(--mouse-y, 50%), color-mix(in srgb, var(--theme-primary) 10%, transparent) 0%, transparent 60%);
        pointer-events: none;
        opacity: 0;
        transition: opacity 0.3s;
    }

    /* Glare effect */
    .glass-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 50%;
        height: 100%;
        background: linear-gradient(to right, rgba(255,255,255,0) 0%, rgba(255,255,255,0.03) 50%, rgba(255,255,255,0) 100%);
        transform: skewX(-25deg);
        transition: all 0.7s ease;
        z-index: 1;
        pointer-events: none;
    }

    .glass-card:hover {
        transform: translateY(-6px) scale(1.02);
        border-color: color-mix(in srgb, var(--theme-primary) 30%, transparent);
        box-shadow: 0 15px 45px color-mix(in srgb, var(--theme-primary) 15%, transparent), 0 0 60px color-mix(in srgb, var(--theme-secondary) 8%, transparent);
    }

    .glass-card:hover::before { 
        left: 200%; 
    }
    .glass-card:hover::after { opacity: 1; }

    /* Neon border cards */
    .neon-card {
        background: var(--neuro-bg-card);
        border: 1px solid transparent;
        border-radius: 16px;
        padding: 20px;
        position: relative;
        background-clip: padding-box;
    }

    .neon-card::before {
        content: '';
        position: absolute;
        top: -1px;
        left: -1px;
        right: -1px;
        bottom: -1px;
        background: linear-gradient(135deg, var(--neuro-primary), var(--neuro-secondary), var(--neuro-accent));
        border-radius: 17px;
        z-index: -1;
        opacity: 0.5;
        transition: opacity 0.3s;
    }

    .neon-card:hover::before {
        opacity: 1;
    }

    /* Glowing buttons */
    .neuro-btn {
        background: linear-gradient(135deg, var(--neuro-primary), var(--neuro-secondary));
        color: white !important;
        border: none;
        border-radius: 12px;
        padding: 14px 28px;
        font-weight: 600;
        font-size: 15px;
        cursor: pointer;
        position: relative;
        overflow: hidden;
        transition: all 0.3s ease;
        text-decoration: none;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        gap: 8px;
    }

    .neuro-btn::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.3), transparent);
        transition: left 0.5s;
    }

    .neuro-btn:hover {
        transform: translateY(-2px);
        box-shadow: var(--neuro-glow-strong);
    }

    .neuro-btn:hover::before {
        left: 100%;
    }

    /* Outline button */
    .neuro-btn-outline {
        background: transparent;
        border: 2px solid var(--neuro-primary);
        color: var(--neuro-primary) !important;
        border-radius: 12px;
        padding: 12px 26px;
        font-weight: 600;
        font-size: 15px;
        cursor: pointer;
        transition: all 0.3s ease;
    }

    .neuro-btn-outline:hover {
        background: rgba(0, 212, 255, 0.1);
        box-shadow: var(--neuro-glow);
    }

    /* Typography */
    .neuro-title {
        font-family: 'Orbitron', sans-serif;
        font-size: 48px;
        font-weight: 700;
        background: linear-gradient(135deg, var(--neuro-primary), var(--neuro-secondary), var(--neuro-accent));
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        letter-spacing: 2px;
        animation: titleGlow 3s ease-in-out infinite alternate;
    }

    @keyframes titleGlow {
        0% { filter: brightness(1); }
        100% { filter: brightness(1.2); }
    }

    .neuro-title-large {
        font-family: 'Orbitron', sans-serif;
        font-size: 64px;
        font-weight: 800;
        background: linear-gradient(135deg, #fff 0%, var(--neuro-primary) 40%, var(--neuro-secondary) 70%, var(--neuro-accent) 100%);
        background-size: 200% auto;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        letter-spacing: 3px;
        animation: gradientText 4s linear infinite;
    }

    @keyframes gradientText {
        0% { background-position: 0% center; }
        100% { background-position: 200% center; }
    }

    .neuro-subtitle {
        font-family: 'Rajdhani', sans-serif;
        font-size: 20px;
        color: var(--neuro-text-muted);
        font-weight: 400;
        line-height: 1.6;
        letter-spacing: 0.5px;
    }

    .neuro-heading {
        font-family: 'Orbitron', sans-serif;
        font-size: 28px;
        font-weight: 600;
        color: var(--neuro-text);
        margin-bottom: 16px;
        letter-spacing: 1px;
    }

    .neuro-label {
        font-family: 'Rajdhani', sans-serif;
        font-size: 14px;
        color: var(--neuro-text-muted);
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 1.5px;
    }

    /* KPI metrics */
    .kpi-container {
        display: flex;
        gap: 16px;
        flex-wrap: wrap;
    }

    .kpi-card {
        flex: 1;
        min-width: 180px;
        background: var(--neuro-bg-card);
        border: 1px solid var(--neuro-border);
        border-radius: 16px;
        padding: 20px;
        text-align: center;
        transition: all 0.3s ease;
    }

    .kpi-card:hover {
        transform: translateY(-3px);
        border-color: var(--neuro-primary);
        box-shadow: var(--neuro-glow);
    }

    .kpi-value {
        font-family: 'Orbitron', sans-serif;
        font-size: 36px;
        font-weight: 700;
        color: var(--neuro-primary);
        line-height: 1;
    }

    .kpi-label {
        font-family: 'Rajdhani', sans-serif;
        font-size: 13px;
        color: var(--neuro-text-muted);
        margin-top: 8px;
        text-transform: uppercase;
        letter-spacing: 1.5px;
        font-weight: 600;
    }

    .kpi-change {
        font-size: 14px;
        margin-top: 8px;
        font-weight: 500;
    }

    .kpi-change.positive { color: var(--neuro-accent); }
    .kpi-change.negative { color: var(--neuro-warning); }

    /* Sidebar navigation */
    .neuro-sidebar {
        position: fixed;
        left: 0;
        top: 0;
        width: 280px;
        height: 100vh;
        background: linear-gradient(180deg, rgba(5, 5, 16, 0.95), rgba(10, 10, 30, 0.95));
        backdrop-filter: blur(20px);
        border-right: 1px solid var(--neuro-border);
        z-index: 100;
        display: flex;
        flex-direction: column;
        padding: 24px 16px;
    }

    .sidebar-logo {
        display: flex;
        align-items: center;
        gap: 12px;
        padding: 16px;
        margin-bottom: 32px;
    }

    .logo-icon {
        width: 48px;
        height: 48px;
        background: linear-gradient(135deg, var(--neuro-primary), var(--neuro-secondary));
        border-radius: 14px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 24px;
        box-shadow: var(--neuro-glow);
    }

    .logo-text {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 22px;
        font-weight: 700;
        background: linear-gradient(135deg, var(--neuro-primary), var(--neuro-secondary));
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }

    .nav-section {
        margin-bottom: 24px;
    }

    .nav-section-title {
        font-size: 11px;
        color: var(--neuro-text-muted);
        text-transform: uppercase;
        letter-spacing: 2px;
        padding: 0 16px;
        margin-bottom: 12px;
    }

    .nav-item {
        display: flex;
        align-items: center;
        gap: 12px;
        padding: 14px 16px;
        border-radius: 12px;
        color: var(--neuro-text-muted);
        cursor: pointer;
        transition: all 0.3s ease;
        margin-bottom: 4px;
        font-size: 15px;
        font-weight: 500;
    }

    .nav-item:hover {
        background: rgba(0, 212, 255, 0.08);
        color: var(--neuro-primary);
    }

    .nav-item.active {
        background: linear-gradient(135deg, rgba(0, 212, 255, 0.15), rgba(123, 47, 190, 0.15));
        color: var(--neuro-primary);
        border: 1px solid rgba(0, 212, 255, 0.2);
    }

    .nav-icon {
        font-size: 18px;
        width: 24px;
        text-align: center;
    }

    .nav-badge {
        margin-left: auto;
        background: var(--neuro-primary);
        color: #050510;
        font-size: 11px;
        padding: 2px 8px;
        border-radius: 10px;
        font-weight: 600;
    }

    /* Main content area */
    .neuro-main {
        margin-left: 280px;
        padding: 32px;
        min-height: 100vh;
    }

    /* Animations */
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    @keyframes slideInLeft {
        from {
            opacity: 0;
            transform: translateX(-30px);
        }
        to {
            opacity: 1;
            transform: translateX(0);
        }
    }

    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.5; }
    }

    @keyframes glow {
        0%, 100% { box-shadow: 0 0 20px rgba(0, 212, 255, 0.3); }
        50% { box-shadow: 0 0 40px rgba(0, 212, 255, 0.6); }
    }

    @keyframes float {
        0%, 100% { transform: translateY(0); }
        50% { transform: translateY(-10px); }
    }

    .animate-fade-in {
        animation: fadeInUp 0.6s ease-out forwards;
    }

    .animate-slide-in {
        animation: slideInLeft 0.5s ease-out forwards;
    }

    .animate-pulse {
        animation: pulse 2s ease-in-out infinite;
    }

    .animate-glow {
        animation: glow 2s ease-in-out infinite;
    }

    .animate-float {
        animation: float 3s ease-in-out infinite;
    }

    /* Stagger animations */
    .stagger-1 { animation-delay: 0.1s; }
    .stagger-2 { animation-delay: 0.2s; }
    .stagger-3 { animation-delay: 0.3s; }
    .stagger-4 { animation-delay: 0.4s; }
    .stagger-5 { animation-delay: 0.5s; }

    /* Input fields */
    .neuro-input {
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid var(--neuro-border);
        border-radius: 12px;
        padding: 14px 18px;
        color: var(--neuro-text);
        font-size: 15px;
        width: 100%;
        transition: all 0.3s ease;
    }

    .neuro-input:focus {
        outline: none;
        border-color: var(--neuro-primary);
        box-shadow: 0 0 20px rgba(0, 212, 255, 0.2);
    }

    .neuro-input::placeholder {
        color: var(--neuro-text-muted);
    }

    /* Select dropdown */
    .neuro-select {
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid var(--neuro-border);
        border-radius: 12px;
        padding: 14px 18px;
        color: var(--neuro-text);
        font-size: 15px;
        width: 100%;
        cursor: pointer;
        transition: all 0.3s ease;
    }

    .neuro-select:focus {
        outline: none;
        border-color: var(--neuro-primary);
    }

    /* Tabs */
    .neuro-tabs {
        display: flex;
        gap: 8px;
        background: rgba(0, 0, 0, 0.3);
        padding: 6px;
        border-radius: 14px;
        margin-bottom: 24px;
    }

    .neuro-tab {
        padding: 12px 24px;
        border-radius: 10px;
        font-weight: 500;
        cursor: pointer;
        transition: all 0.3s ease;
        color: var(--neuro-text-muted);
        font-size: 14px;
    }

    .neuro-tab:hover {
        color: var(--neuro-text);
        background: rgba(255, 255, 255, 0.05);
    }

    .neuro-tab.active {
        background: linear-gradient(135deg, var(--neuro-primary), var(--neuro-secondary));
        color: white;
        box-shadow: var(--neuro-glow);
    }

    /* Progress bars */
    .neuro-progress {
        height: 8px;
        background: rgba(255, 255, 255, 0.1);
        border-radius: 4px;
        overflow: hidden;
    }

    .neuro-progress-bar {
        height: 100%;
        background: linear-gradient(90deg, var(--neuro-primary), var(--neuro-secondary), var(--neuro-accent));
        border-radius: 4px;
        transition: width 0.5s ease;
    }

    /* Scrollbar */
    ::-webkit-scrollbar {
        width: 6px;
        height: 6px;
    }

    ::-webkit-scrollbar-track {
        background: rgba(5, 5, 16, 0.5);
    }

    ::-webkit-scrollbar-thumb {
        background: linear-gradient(180deg, var(--neuro-primary), var(--neuro-secondary));
        border-radius: 3px;
    }

    ::-webkit-scrollbar-thumb:hover {
        background: var(--neuro-primary);
    }

    /* Loading spinner */
    .neuro-spinner {
        width: 50px;
        height: 50px;
        border: 3px solid rgba(0, 212, 255, 0.2);
        border-top-color: var(--neuro-primary);
        border-radius: 50%;
        animation: spin 1s linear infinite;
    }

    @keyframes spin {
        to { transform: rotate(360deg); }
    }

    /* DataFrame styling */
    .dataframe-container {
        background: var(--neuro-bg-card);
        border: 1px solid var(--neuro-border);
        border-radius: 16px;
        overflow: hidden;
    }

    /* Expanders */
    .neuro-accordion {
        background: var(--neuro-bg-card);
        border: 1px solid var(--neuro-border);
        border-radius: 16px;
        margin-bottom: 16px;
        overflow: hidden;
    }

    .neuro-accordion-header {
        padding: 20px;
        cursor: pointer;
        display: flex;
        justify-content: space-between;
        align-items: center;
        transition: all 0.3s ease;
    }

    .neuro-accordion-header:hover {
        background: rgba(0, 212, 255, 0.05);
    }

    .neuro-accordion-content {
        padding: 0 20px 20px;
    }

    /* Alerts */
    .neuro-alert {
        padding: 16px 20px;
        border-radius: 12px;
        margin-bottom: 16px;
        display: flex;
        align-items: center;
        gap: 12px;
    }

    .neuro-alert-info {
        background: rgba(0, 212, 255, 0.1);
        border: 1px solid rgba(0, 212, 255, 0.3);
    }

    .neuro-alert-success {
        background: rgba(0, 255, 136, 0.1);
        border: 1px solid rgba(0, 255, 136, 0.3);
    }

    .neuro-alert-warning {
        background: rgba(255, 107, 107, 0.1);
        border: 1px solid rgba(255, 107, 107, 0.3);
    }

    /* File uploader */
    .neuro-dropzone {
        border: 2px dashed rgba(0, 212, 255, 0.3);
        border-radius: 20px;
        padding: 40px;
        text-align: center;
        transition: all 0.3s ease;
        cursor: pointer;
    }

    .neuro-dropzone:hover {
        border-color: var(--neuro-primary);
        background: rgba(0, 212, 255, 0.05);
    }

    .neuro-dropzone-icon {
        font-size: 48px;
        margin-bottom: 16px;
    }

    /* Hero section */
    .hero-section {
        min-height: 100vh;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        text-align: center;
        padding: 60px 20px;
        position: relative;
    }

    .hero-glow {
        position: absolute;
        width: 600px;
        height: 600px;
        background: radial-gradient(circle, rgba(0, 212, 255, 0.15) 0%, transparent 70%);
        border-radius: 50%;
        z-index: -1;
        animation: pulse 4s ease-in-out infinite;
    }

    /* Dashboard grid */
    .dashboard-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
        gap: 24px;
    }

    /* Chart container */
    .chart-container {
        background: var(--neuro-bg-card);
        border: 1px solid var(--neuro-border);
        border-radius: 20px;
        padding: 24px;
        position: relative;
    }

    .chart-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 20px;
    }

    .chart-title {
        font-family: 'Orbitron', sans-serif;
        font-size: 18px;
        font-weight: 600;
        color: var(--neuro-text);
    }

    /* Theme switcher */
    .theme-switcher {
        position: fixed;
        top: 20px;
        right: 20px;
        z-index: 200;
        display: flex;
        gap: 8px;
    }

    .theme-btn {
        width: 32px;
        height: 32px;
        border-radius: 50%;
        border: 2px solid transparent;
        cursor: pointer;
        transition: all 0.3s ease;
    }

    .theme-btn:hover {
        transform: scale(1.1);
    }

    .theme-btn.active {
        border-color: white;
        box-shadow: 0 0 15px currentColor;
    }

    /* Tooltips */
    .neuro-tooltip {
        position: relative;
    }

    .neuro-tooltip::after {
        content: attr(data-tooltip);
        position: absolute;
        bottom: 100%;
        left: 50%;
        transform: translateX(-50%);
        padding: 8px 12px;
        background: var(--neuro-bg-card);
        border: 1px solid var(--neuro-border);
        border-radius: 8px;
        font-size: 13px;
        white-space: nowrap;
        opacity: 0;
        visibility: hidden;
        transition: all 0.3s ease;
    }

    .neuro-tooltip:hover::after {
        opacity: 1;
        visibility: visible;
    }

    /* Chip/Tag */
    .neuro-chip {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        padding: 6px 14px;
        background: rgba(0, 212, 255, 0.1);
        border: 1px solid rgba(0, 212, 255, 0.3);
        border-radius: 20px;
        font-size: 13px;
        color: var(--neuro-primary);
    }

    /* Divider */
    .neuro-divider {
        height: 1px;
        background: linear-gradient(90deg, transparent, var(--neuro-border), transparent);
        margin: 24px 0;
    }

    /* Streamlit overrides */
    [data-testid="stMetricValue"] {
        font-family: 'Orbitron', sans-serif !important;
        font-size: 28px !important;
        font-weight: 700 !important;
        color: var(--neuro-primary) !important;
    }

    [data-testid="stMetricLabel"] {
        font-family: 'Rajdhani', sans-serif !important;
        font-size: 13px !important;
        color: var(--neuro-text-muted) !important;
        text-transform: uppercase !important;
        letter-spacing: 1.5px !important;
        font-weight: 600 !important;
    }

    [data-testid="stMetric"] {
        background: var(--neuro-bg-card) !important;
        border: 1px solid var(--neuro-border) !important;
        border-radius: 16px !important;
        padding: 20px !important;
        position: relative !important;
        overflow: hidden !important;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
    }

    [data-testid="stMetric"]::before {
        content: '' !important;
        position: absolute !important;
        top: 0 !important;
        left: 0 !important;
        right: 0 !important;
        height: 3px !important;
        background: linear-gradient(90deg, var(--neuro-primary), var(--neuro-secondary)) !important;
        border-radius: 3px 3px 0 0 !important;
    }

    [data-testid="stMetric"]:hover {
        border-color: rgba(0, 212, 255, 0.3) !important;
        box-shadow: 0 8px 32px rgba(0, 212, 255, 0.12) !important;
        transform: translateY(-3px) !important;
    }

    /* Section header */
    .section-header {
        display: flex;
        align-items: center;
        gap: 12px;
        margin-bottom: 24px;
    }

    .section-icon {
        width: 40px;
        height: 40px;
        background: linear-gradient(135deg, var(--neuro-primary), var(--neuro-secondary));
        border-radius: 12px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 20px;
    }

    .section-title {
        font-family: 'Orbitron', sans-serif;
        font-size: 24px;
        font-weight: 600;
    }

    /* Responsive */
    @media (max-width: 1200px) {
        .neuro-sidebar {
            width: 80px;
            padding: 16px 8px;
        }
        .logo-text, .nav-section-title, .nav-item span {
            display: none;
        }
        .nav-item {
            justify-content: center;
            padding: 14px;
        }
        .neuro-main {
            margin-left: 80px;
        }
    }

    @media (max-width: 768px) {
        .neuro-sidebar {
            transform: translateX(-100%);
            width: 280px;
        }
        .neuro-main {
            margin-left: 0;
            padding: 16px;
        }
    }
    </style>
    """


def get_animation_css():
    return """
    <style>
    /* Page transitions */
    .page-transition-enter {
        opacity: 0;
        transform: translateY(20px);
    }

    .page-transition-enter-active {
        opacity: 1;
        transform: translateY(0);
        transition: opacity 0.4s ease-out, transform 0.4s ease-out;
    }

    /* Card hover effects */
    .card-magnetic {
        transition: transform 0.3s ease;
    }

    .card-magnetic:hover {
        transform: translateY(-8px) scale(1.02);
    }

    /* Mouse glow effect */
    .mouse-glow-container {
        position: relative;
    }

    .mouse-glow {
        position: absolute;
        width: 300px;
        height: 300px;
        background: radial-gradient(circle, rgba(0, 212, 255, 0.2) 0%, transparent 70%);
        border-radius: 50%;
        pointer-events: none;
        transform: translate(-50%, -50%);
        z-index: 0;
    }

    /* Scanning effect */
    .scan-line {
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 2px;
        background: linear-gradient(90deg, transparent, var(--neuro-primary), transparent);
        animation: scan 3s ease-in-out infinite;
    }

    @keyframes scan {
        0%, 100% { top: 0; opacity: 0; }
        50% { opacity: 1; }
    }

    /* Matrix rain effect (subtle) */
    .matrix-bg {
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        overflow: hidden;
        opacity: 0.03;
    }

    .matrix-char {
        position: absolute;
        color: var(--neuro-primary);
        font-family: monospace;
        font-size: 14px;
        animation: matrixFall linear infinite;
    }

    @keyframes matrixFall {
        0% { transform: translateY(-100%); }
        100% { transform: translateY(100%); }
    }

    /* AI thinking dots */
    .thinking-dots {
        display: flex;
        gap: 6px;
    }

    .thinking-dot {
        width: 8px;
        height: 8px;
        background: var(--neuro-primary);
        border-radius: 50%;
        animation: thinkingPulse 1.4s ease-in-out infinite;
    }

    .thinking-dot:nth-child(2) { animation-delay: 0.2s; }
    .thinking-dot:nth-child(3) { animation-delay: 0.4s; }

    @keyframes thinkingPulse {
        0%, 80%, 100% { transform: scale(0.6); opacity: 0.5; }
        40% { transform: scale(1); opacity: 1; }
    }

    /* Neon pulse */
    .neon-pulse {
        animation: neonPulse 2s ease-in-out infinite;
    }

    @keyframes neonPulse {
        0%, 100% { 
            box-shadow: 0 0 10px rgba(0, 212, 255, 0.3);
            border-color: rgba(0, 212, 255, 0.3);
        }
        50% { 
            box-shadow: 0 0 30px rgba(0, 212, 255, 0.6);
            border-color: rgba(0, 212, 255, 0.8);
        }
    }

    /* Floating animation */
    .float-animation {
        animation: floatAnimation 6s ease-in-out infinite;
    }

    @keyframes floatAnimation {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-20px); }
    }

    /* Reveal animation */
    .reveal-on-scroll {
        opacity: 0;
        transform: translateY(30px);
        transition: all 0.6s ease-out;
    }

    .reveal-on-scroll.visible {
        opacity: 1;
        transform: translateY(0);
    }

    /* Counter animation */
    @keyframes countUp {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
    }

    /* Button ripple */
    .ripple {
        position: absolute;
        border-radius: 50%;
        background: rgba(255, 255, 255, 0.4);
        transform: scale(0);
        animation: rippleEffect 0.6s linear;
        pointer-events: none;
    }

    @keyframes rippleEffect {
        to {
            transform: scale(4);
            opacity: 0;
        }
    }

    /* Chart entry animation */
    .chart-bar {
        transform: scaleY(0);
        transform-origin: bottom;
        animation: chartGrow 0.8s ease-out forwards;
    }

    @keyframes chartGrow {
        to { transform: scaleY(1); }
    }

    .chart-bar-delay-1 { animation-delay: 0.1s; }
    .chart-bar-delay-2 { animation-delay: 0.2s; }
    .chart-bar-delay-3 { animation-delay: 0.3s; }
    .chart-bar-delay-4 { animation-delay: 0.4s; }
    .chart-bar-delay-5 { animation-delay: 0.5s; }

    /* Shimmer loading */
    .shimmer {
        background: linear-gradient(90deg, 
            rgba(255,255,255,0.03) 25%, 
            rgba(255,255,255,0.08) 50%, 
            rgba(255,255,255,0.03) 75%);
        background-size: 200% 100%;
        animation: shimmer 1.5s infinite;
    }

    @keyframes shimmer {
        0% { background-position: -200% 0; }
        100% { background-position: 200% 0; }
    }

    /* Gradient text animation */
    .gradient-text-animated {
        background-size: 200% auto;
        animation: gradientMove 3s linear infinite;
    }

    @keyframes gradientMove {
        0% { background-position: 0% center; }
        100% { background-position: 200% center; }
    }

    /* Orbiting animation */
    .orbit-container {
        position: relative;
        width: 100px;
        height: 100px;
    }

    .orbit-center {
        position: absolute;
        top: 50%;
        left: 50%;
        transform: translate(-50%, -50%);
    }

    .orbit-ring {
        position: absolute;
        top: 50%;
        left: 50%;
        width: 80px;
        height: 80px;
        border: 1px solid rgba(0, 212, 255, 0.3);
        border-radius: 50%;
        transform: translate(-50%, -50%);
    }

    .orbit-dot {
        position: absolute;
        width: 8px;
        height: 8px;
        background: var(--neuro-primary);
        border-radius: 50%;
        animation: orbit 3s linear infinite;
    }

    @keyframes orbit {
        from { transform: rotate(0deg) translateX(40px) rotate(0deg); }
        to { transform: rotate(360deg) translateX(40px) rotate(-360deg); }
    }

    /* Typewriter effect */
    .typewriter {
        overflow: hidden;
        white-space: nowrap;
        animation: typewriter 3s steps(40) forwards;
    }

    @keyframes typewriter {
        from { width: 0; }
        to { width: 100%; }
    }

    /* Blinking cursor */
    .cursor-blink {
        animation: blink 1s step-end infinite;
    }

    @keyframes blink {
        50% { opacity: 0; }
    }

    /* Shake animation */
    .shake {
        animation: shake 0.5s ease-in-out;
    }

    @keyframes shake {
        0%, 100% { transform: translateX(0); }
        25% { transform: translateX(-5px); }
        75% { transform: translateX(5px); }
    }

    /* Bounce */
    .bounce {
        animation: bounce 0.6s ease-in-out;
    }

    @keyframes bounce {
        0%, 100% { transform: translateY(0); }
        50% { transform: translateY(-20px); }
    }

    /* Spin */
    .spin {
        animation: spin 1s linear infinite;
    }

    @keyframes spin {
        to { transform: rotate(360deg); }
    }

    /* Morphing border */
    .morph-border {
        position: relative;
    }

    .morph-border::before {
        content: '';
        position: absolute;
        inset: -2px;
        background: linear-gradient(45deg, var(--neuro-primary), var(--neuro-secondary), var(--neuro-accent), var(--neuro-primary));
        background-size: 300% 300%;
        border-radius: 18px;
        animation: morphGradient 4s ease infinite;
        z-index: -1;
    }

    @keyframes morphGradient {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    </style>
    """


def get_css_theme_vars(theme_name):
    themes = {
        "cyberpunk": {
            "primary": "#00FFFF",
            "secondary": "#FF00FF",
            "accent": "#00FF00",
            "bg_dark": "#0a0a0f",
            "bg_card": "rgba(20, 20, 35, 0.8)",
            "text": "#FFFFFF",
            "glow": "0 0 30px rgba(0, 255, 255, 0.4)"
        },
        "tesla": {
            "primary": "#171A20",
            "secondary": "#3B9EFF",
            "accent": "#FFFFFF",
            "bg_dark": "#000000",
            "bg_card": "rgba(23, 26, 32, 0.9)",
            "text": "#FFFFFF",
            "glow": "0 0 20px rgba(59, 158, 255, 0.3)"
        },
        "matrix": {
            "primary": "#00FF00",
            "secondary": "#008800",
            "accent": "#00FF66",
            "bg_dark": "#0D0D0D",
            "bg_card": "rgba(0, 20, 0, 0.8)",
            "text": "#00FF00",
            "glow": "0 0 30px rgba(0, 255, 0, 0.4)"
        },
        "holographic": {
            "primary": "#00D4FF",
            "secondary": "#7B2FBE",
            "accent": "#E0E0FF",
            "bg_dark": "#0A0A1A",
            "bg_card": "rgba(20, 20, 50, 0.7)",
            "text": "#E8E8FF",
            "glow": "0 0 40px rgba(0, 212, 255, 0.5)"
        },
        "midnight": {
            "primary": "#9B59B6",
            "secondary": "#3498DB",
            "accent": "#E74C3C",
            "bg_dark": "#1a1a2e",
            "bg_card": "rgba(30, 30, 60, 0.8)",
            "text": "#ECF0F1",
            "glow": "0 0 30px rgba(155, 89, 182, 0.4)"
        },
        "glass": {
            "primary": "#007AFF",
            "secondary": "#5856D6",
            "accent": "#34C759",
            "bg_dark": "rgba(0, 0, 0, 0.2)",
            "bg_card": "rgba(255, 255, 255, 0.08)",
            "text": "#FFFFFF",
            "glow": "0 0 30px rgba(0, 122, 255, 0.3)"
        }
    }
    
    theme = themes.get(theme_name, themes["holographic"])
    
    return f"""
    <style>
        [data-theme="{theme_name}"] {{
            --neuro-primary: {theme['primary']};
            --neuro-secondary: {theme['secondary']};
            --neuro-accent: {theme['accent']};
            --neuro-bg-dark: {theme['bg_dark']};
            --neuro-bg-card: {theme['bg_card']};
            --neuro-text: {theme['text']};
            --neuro-glow: {theme['glow']};
        }}
    </style>
    """


def get_all_css(theme="holographic"):
    return get_base_css() + get_animation_css() + get_css_theme_vars(theme)