"""
NeuroVision AI - Enhanced JavaScript Effects
Advanced animations, micro-interactions, and visual effects
"""

def get_enhanced_js():
    return """
    <script>
    // ============================================
    // NEUROVISION AI - ENHANCED ANIMATIONS v2
    // ============================================

    (function() {
        'use strict';

        // Store re-usable function references
        var reinitFns = [];

        // ============================================
        // FLOATING PARTICLES SYSTEM
        // ============================================
        function createParticles() {
            if (document.getElementById('neuro-particles')) return;
            var container = document.createElement('div');
            container.className = 'particles-container';
            container.id = 'neuro-particles';
            document.body.appendChild(container);

            var colors = [
                getComputedStyle(document.documentElement).getPropertyValue('--theme-primary').trim() || '#00D4FF',
                getComputedStyle(document.documentElement).getPropertyValue('--theme-secondary').trim() || '#7B2FBE',
                getComputedStyle(document.documentElement).getPropertyValue('--theme-accent').trim() || '#00FF88'
            ];

            for (var i = 0; i < 30; i++) {
                var particle = document.createElement('div');
                particle.className = 'particle';
                particle.style.left = Math.random() * 100 + '%';
                particle.style.animationDelay = Math.random() * 20 + 's';
                particle.style.animationDuration = (15 + Math.random() * 15) + 's';
                particle.style.width = (2 + Math.random() * 4) + 'px';
                particle.style.height = particle.style.width;
                particle.style.background = colors[Math.floor(Math.random() * colors.length)];
                particle.style.opacity = 0.1 + Math.random() * 0.4;
                container.appendChild(particle);
            }
        }

        // ============================================
        // MOUSE REACTIVE GLOW
        // ============================================
        function initMouseGlow() {
            if (document.querySelector('.mouse-glow-follow')) return;
            var glowEl = document.createElement('div');
            glowEl.className = 'mouse-glow-follow';
            glowEl.style.cssText = 'position:fixed;width:400px;height:400px;background:radial-gradient(circle,color-mix(in srgb, var(--theme-primary) 8%, transparent) 0%,transparent 70%);border-radius:50%;pointer-events:none;transform:translate(-50%,-50%);z-index:0;mix-blend-mode:screen;';
            document.body.appendChild(glowEl);

            document.addEventListener('mousemove', function(e) {
                glowEl.style.left = e.clientX + 'px';
                glowEl.style.top = e.clientY + 'px';
            });
        }

        // ============================================
        // CARD MAGNETIC HOVER EFFECT
        // ============================================
        function initMagneticCards() {
            var cards = document.querySelectorAll('.glass-card, .neon-card, .kpi-card');
            cards.forEach(function(card) {
                if (card.dataset.neuroHover) return;
                card.dataset.neuroHover = '1';
                card.addEventListener('mouseenter', function() {
                    this.style.transform = 'translateY(-8px) scale(1.02)';
                    this.style.transition = 'all 0.3s cubic-bezier(0.175, 0.885, 0.32, 1.275)';
                });
                card.addEventListener('mouseleave', function() {
                    this.style.transform = 'translateY(0) scale(1)';
                });
            });
        }

        // ============================================
        // BUTTON RIPPLE EFFECT
        // ============================================
        function initRippleButtons() {
            var buttons = document.querySelectorAll('.neuro-btn, .stButton > button');
            buttons.forEach(function(btn) {
                if (btn.dataset.neuroRipple) return;
                btn.dataset.neuroRipple = '1';
                btn.style.position = 'relative';
                btn.style.overflow = 'hidden';
                btn.addEventListener('click', function(e) {
                    var rect = this.getBoundingClientRect();
                    var x = e.clientX - rect.left;
                    var y = e.clientY - rect.top;
                    var ripple = document.createElement('span');
                    ripple.className = 'ripple';
                    ripple.style.cssText = 'position:absolute;background:rgba(255,255,255,0.4);border-radius:50%;width:100px;height:100px;left:' + (x - 50) + 'px;top:' + (y - 50) + 'px;transform:scale(0);animation:rippleEffect 0.6s linear;pointer-events:none;';
                    this.appendChild(ripple);
                    setTimeout(function() { ripple.remove(); }, 600);
                });
            });
        }

        // ============================================
        // SMOOTH SCROLL REVEAL
        // ============================================
        function initScrollReveal() {
            var observer = new IntersectionObserver(function(entries) {
                entries.forEach(function(entry) {
                    if (entry.isIntersecting) {
                        entry.target.classList.add('visible');
                    }
                });
            }, { threshold: 0.1 });

            document.querySelectorAll('.reveal-on-scroll').forEach(function(el) {
                observer.observe(el);
            });
        }

        // ============================================
        // COUNTER ANIMATION
        // ============================================
        function initCounters() {
            var counters = document.querySelectorAll('.kpi-value, [data-counter]');
            counters.forEach(function(counter) {
                if (counter.dataset.neuroCounted) return;
                counter.dataset.neuroCounted = '1';
                var end = parseFloat(counter.dataset.counter || counter.textContent);
                if (isNaN(end)) return;
                var duration = 2000;
                var start = 0;
                var startTime = performance.now();

                function updateCounter(currentTime) {
                    var elapsed = currentTime - startTime;
                    var progress = Math.min(elapsed / duration, 1);
                    var easeOut = 1 - Math.pow(1 - progress, 3);
                    var current = start + (end - start) * easeOut;
                    counter.textContent = end % 1 === 0 ? Math.floor(current) : current.toFixed(2);
                    if (progress < 1) {
                        requestAnimationFrame(updateCounter);
                    }
                }
                requestAnimationFrame(updateCounter);
            });
        }

        // ============================================
        // PARALLAX EFFECT
        // ============================================
        function initParallax() {
            var ticking = false;
            window.addEventListener('scroll', function() {
                if (!ticking) {
                    window.requestAnimationFrame(function() {
                        var scrolled = window.pageYOffset;
                        var heroGlow = document.querySelector('.hero-glow');
                        if (heroGlow) {
                            heroGlow.style.transform = 'translateY(' + (scrolled * 0.3) + 'px)';
                        }
                        ticking = false;
                    });
                    ticking = true;
                }
            });
        }

        // ============================================
        // HOVER TILT EFFECT
        // ============================================
        function initTiltEffect() {
            var cards = document.querySelectorAll('.glass-card');
            cards.forEach(function(card) {
                if (card.dataset.neuroTilt) return;
                card.dataset.neuroTilt = '1';
                card.addEventListener('mousemove', function(e) {
                    var rect = this.getBoundingClientRect();
                    var x = e.clientX - rect.left;
                    var y = e.clientY - rect.top;
                    var centerX = rect.width / 2;
                    var centerY = rect.height / 2;
                    var rotateX = (y - centerY) / 20;
                    var rotateY = (centerX - x) / 20;
                    this.style.transform = 'perspective(1000px) rotateX(' + rotateX + 'deg) rotateY(' + rotateY + 'deg) scale(1.02)';
                });
                card.addEventListener('mouseleave', function() {
                    this.style.transform = 'perspective(1000px) rotateX(0) rotateY(0) scale(1)';
                });
            });
        }

        // ============================================
        // THEME SWITCHING (Streamlit bridge)
        // ============================================
        window.switchNeuroTheme = function(themeName) {
            localStorage.setItem('neurovision-theme', themeName);
            var event = new CustomEvent('themeChange', { detail: themeName });
            window.dispatchEvent(event);
        };

        // ============================================
        // KEYBOARD SHORTCUTS
        // ============================================
        function initKeyboardShortcuts() {
            document.addEventListener('keydown', function(e) {
                if ((e.ctrlKey || e.metaKey) && e.key >= '1' && e.key <= '8') {
                    e.preventDefault();
                    var pageKeys = ['home', 'overview', 'eda', 'preprocessing', 'encoding', 'features', 'training', 'insights'];
                    var pageIndex = parseInt(e.key) - 1;
                    if (pageIndex < pageKeys.length) {
                        var btn = document.querySelector('[key="nav_' + pageKeys[pageIndex] + '"]');
                        if (btn) btn.click();
                    }
                }
                if (e.key === 'Escape') {
                    document.querySelectorAll('.neuro-modal').forEach(function(m) { m.remove(); });
                }
            });
        }

        // ============================================
        // STREAMLIT RE-RENDER HANDLER
        // ============================================
        function initStreamlitObserver() {
            var observer = new MutationObserver(function() {
                setTimeout(function() {
                    initMagneticCards();
                    initRippleButtons();
                    initTiltEffect();
                    initCounters();
                }, 100);
            });
            observer.observe(document.body, { childList: true, subtree: true });
        }

        // ============================================
        // INITIALIZE ALL
        // ============================================
        function init() {
            createParticles();
            initMouseGlow();
            initMagneticCards();
            initRippleButtons();
            initScrollReveal();
            initParallax();
            initKeyboardShortcuts();
            initStreamlitObserver();
            setTimeout(initTiltEffect, 1000);
            setTimeout(initCounters, 1500);
        }

        if (document.readyState === 'loading') {
            document.addEventListener('DOMContentLoaded', init);
        } else {
            init();
        }
    })();
    </script>

    <style>
    @keyframes rippleEffect {
        to { transform: scale(4); opacity: 0; }
    }
    .mouse-glow-follow {
        transition: left 0.1s ease-out, top 0.1s ease-out;
    }
    </style>
    """


def get_additional_css():
    return """
    <style>
    .holo-overlay {
        position: fixed; top: 0; left: 0; width: 100%; height: 100%;
        background: linear-gradient(125deg, rgba(0,212,255,0.03) 0%, transparent 40%, rgba(123,47,190,0.03) 100%);
        pointer-events: none; z-index: 1;
    }
    .noise-overlay {
        position: fixed; top: 0; left: 0; width: 100%; height: 100%;
        background-image: url("data:image/svg+xml,%3Csvg viewBox='0 0 200 200' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='noiseFilter'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='4' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23noiseFilter)'/%3E%3C/svg%3E");
        opacity: 0.02; pointer-events: none; z-index: 1;
    }
    .gradient-border::before {
        content: ''; position: absolute; inset: 0; padding: 1px;
        background: linear-gradient(135deg, #00D4FF, #7B2FBE, #00FF88, #00D4FF);
        background-size: 300% 300%; border-radius: inherit;
        -webkit-mask: linear-gradient(#fff 0 0) content-box, linear-gradient(#fff 0 0);
        -webkit-mask-composite: xor; mask-composite: exclude;
        animation: gradientBorder 4s ease infinite;
    }
    @keyframes gradientBorder {
        0%, 100% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
    }
    .glow-text {
        text-shadow: 0 0 10px currentColor, 0 0 20px currentColor, 0 0 40px currentColor;
    }
    .premium-shadow {
        box-shadow: 0 4px 6px rgba(0,0,0,0.1), 0 10px 20px rgba(0,0,0,0.15), 0 0 40px rgba(0,212,255,0.1);
    }
    .glass {
        background: rgba(255,255,255,0.05);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border: 1px solid rgba(255,255,255,0.1);
    }
    .neon-text {
        color: #00D4FF;
        text-shadow: 0 0 5px #00D4FF, 0 0 10px #00D4FF, 0 0 20px #00D4FF, 0 0 40px #00D4FF;
    }
    .pulse-ring::after {
        content: ''; position: absolute; top: -2px; left: -2px; right: -2px; bottom: -2px;
        border: 2px solid #00D4FF; border-radius: inherit;
        animation: pulseRing 2s ease-out infinite;
    }
    @keyframes pulseRing {
        0% { transform: scale(1); opacity: 1; }
        100% { transform: scale(1.1); opacity: 0; }
    }
    .animated-gradient {
        background: linear-gradient(-45deg, #00D4FF, #7B2FBE, #00FF88, #FF6B6B);
        background-size: 400% 400%;
        animation: gradientBG 15s ease infinite;
    }
    @keyframes gradientBG {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    .blinking-cursor::after {
        content: '|'; animation: blink 1s step-end infinite;
    }
    @keyframes blink { 50% { opacity: 0; } }
    .skeleton {
        background: linear-gradient(90deg, rgba(255,255,255,0.03) 25%, rgba(255,255,255,0.08) 50%, rgba(255,255,255,0.03) 75%);
        background-size: 200% 100%;
        animation: shimmer 1.5s infinite;
    }
    @keyframes shimmer {
        0% { background-position: -200% 0; }
        100% { background-position: 200% 0; }
    }
    .focus-ring:focus {
        outline: none; box-shadow: 0 0 0 3px rgba(0,212,255,0.5);
    }
    .draggable { cursor: grab; }
    .draggable:active { cursor: grabbing; }
    ::selection {
        background: rgba(0,212,255,0.3); color: white;
    }
    * {
        transition: background-color 0.3s ease, border-color 0.3s ease;
    }

    /* Aurora borealis effect */
    .aurora {
        position: fixed; top: 0; left: 0; width: 100%; height: 100%;
        pointer-events: none; z-index: 0; opacity: 0.6;
        background:
            radial-gradient(ellipse 80% 50% at 20% 40%, color-mix(in srgb, var(--theme-primary) 15%, transparent) 0%, transparent 60%),
            radial-gradient(ellipse 60% 40% at 80% 20%, color-mix(in srgb, var(--theme-secondary) 15%, transparent) 0%, transparent 55%),
            radial-gradient(ellipse 70% 60% at 50% 90%, color-mix(in srgb, var(--theme-accent) 10%, transparent) 0%, transparent 50%);
        animation: aurora 12s ease-in-out infinite alternate;
    }
    @keyframes aurora {
        0% { opacity: 0.3; transform: scale(1) rotate(0deg); }
        50% { opacity: 0.5; }
        100% { opacity: 0.35; transform: scale(1.05) rotate(1deg); }
    }

    @keyframes fadeInUp {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }

    /* Stagger animation for cards */
    .stagger-1 { animation: fadeInUp 0.6s cubic-bezier(0.175, 0.885, 0.32, 1.275) 0.05s both; }
    .stagger-2 { animation: fadeInUp 0.6s cubic-bezier(0.175, 0.885, 0.32, 1.275) 0.1s both; }
    .stagger-3 { animation: fadeInUp 0.6s cubic-bezier(0.175, 0.885, 0.32, 1.275) 0.15s both; }
    .stagger-4 { animation: fadeInUp 0.6s cubic-bezier(0.175, 0.885, 0.32, 1.275) 0.2s both; }
    .stagger-5 { animation: fadeInUp 0.6s cubic-bezier(0.175, 0.885, 0.32, 1.275) 0.25s both; }
    .stagger-6 { animation: fadeInUp 0.6s cubic-bezier(0.175, 0.885, 0.32, 1.275) 0.3s both; }

    /* Premium metric glow on hover */
    [data-testid="stMetric"]:hover [data-testid="stMetricValue"] {
        text-shadow: 0 0 20px rgba(0,212,255,0.5);
    }

    /* Animated scan line for hero */
    .scan-line-hero {
        position: absolute; top: 0; left: 0; right: 0; height: 2px;
        background: linear-gradient(90deg, transparent, rgba(0,212,255,0.6), transparent);
        animation: scanDown 4s ease-in-out infinite;
    }
    @keyframes scanDown {
        0% { top: 0; opacity: 0; }
        20% { opacity: 1; }
        80% { opacity: 1; }
        100% { top: 100%; opacity: 0; }
    }
    </style>
    """
