THEME_DARK = {
    "bg": "#0A0A1A",
    "bg2": "#1A1A2E",
    "card_bg": "#16213E",
    "primary": "#00D4FF",
    "secondary": "#7B2FBE",
    "accent": "#FF6B35",
    "success": "#00E676",
    "warning": "#FFD600",
    "danger": "#FF1744",
    "text": "#E0E0E0",
    "text_muted": "#8899AA",
    "grid": "#2A2A4A",
    "axis": "#4A4A6A",
}

CHART_COLORS = [
    "#00D4FF", "#7B2FBE", "#FF6B35", "#00E676",
    "#FFD600", "#FF1744", "#2979FF", "#D500F9",
    "#00BFA5", "#FF9100", "#651FFF", "#00E5FF",
]

THEMES = {
    "dark": THEME_DARK,
}

DEFAULT_THEME = THEME_DARK

PLOTLY_TEMPLATE = {
    "layout": {
        "paper_bgcolor": DEFAULT_THEME["bg"],
        "plot_bgcolor": DEFAULT_THEME["bg"],
        "font": {"color": DEFAULT_THEME["text"], "family": "Arial, sans-serif"},
        "title": {"font": {"color": DEFAULT_THEME["primary"], "size": 20}},
        "xaxis": {
            "gridcolor": DEFAULT_THEME["grid"],
            "linecolor": DEFAULT_THEME["axis"],
            "tickfont": {"color": DEFAULT_THEME["text_muted"]},
            "title": {"font": {"color": DEFAULT_THEME["text"]}},
        },
        "yaxis": {
            "gridcolor": DEFAULT_THEME["grid"],
            "linecolor": DEFAULT_THEME["axis"],
            "tickfont": {"color": DEFAULT_THEME["text_muted"]},
            "title": {"font": {"color": DEFAULT_THEME["text"]}},
        },
        "legend": {
            "font": {"color": DEFAULT_THEME["text"]},
            "bgcolor": DEFAULT_THEME["bg2"],
            "bordercolor": DEFAULT_THEME["grid"],
        },
        "hovermode": "closest",
        "margin": {"l": 50, "r": 30, "t": 50, "b": 50},
    }
}
