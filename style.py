# Centralised dark-theme helpers
DARK_BG    = "#0a0a0a"
CARD_BG    = "#111111"
BORDER     = "#1e1e1e"
CYAN       = "#00d4ff"
CYAN2      = "#00aacc"
MAGENTA    = "#ff006e"
GOLD       = "#ffd700"
GREEN      = "#00ff88"
RED        = "#ff4444"
AMBER      = "#ffaa00"
TEXT       = "#ffffff"
SUBTEXT    = "#aaaaaa"

# Plotly layout base
def dark_layout(**kwargs):
    base = dict(
        paper_bgcolor=DARK_BG,
        plot_bgcolor="#0d0d0d",
        font=dict(color=TEXT, family="sans-serif"),
        xaxis=dict(gridcolor="#1e1e1e", linecolor="#333", tickcolor="#555", zerolinecolor="#1e1e1e"),
        yaxis=dict(gridcolor="#1e1e1e", linecolor="#333", tickcolor="#555", zerolinecolor="#1e1e1e"),
        margin=dict(t=30, b=30, l=10, r=10),
        legend=dict(bgcolor="rgba(0,0,0,0)", bordercolor="#333", font=dict(color=TEXT)),
    )
    base.update(kwargs)
    return base

TIER_COLORS = {"High": GREEN, "Mid": AMBER, "Low": RED}

# Inject global CSS
def inject_css():
    import streamlit as st
    st.markdown("""
    <style>
    /* ── Root & body ── */
    html, body, [data-testid="stApp"] {
        background-color: #0a0a0a !important;
        color: #ffffff !important;
    }
    [data-testid="stAppViewContainer"] { background: #0a0a0a !important; }
    [data-testid="stHeader"]           { background: #0a0a0a !important; border-bottom: 1px solid #1e1e1e; }

    /* ── Sidebar ── */
    [data-testid="stSidebar"] {
        background: #0d0d0d !important;
        border-right: 1px solid #1e1e1e;
    }
    [data-testid="stSidebar"] * { color: #ffffff !important; }
    [data-testid="stSidebar"] .stRadio > label { color: #aaaaaa !important; font-size: 13px; }
    [data-testid="stSidebar"] [data-testid="stSelectbox"] div { background: #161616 !important; border: 1px solid #2a2a2a !important; }

    /* ── Metric cards ── */
    [data-testid="stMetric"] {
        background: #111111 !important;
        border: 1px solid #1e1e1e !important;
        border-radius: 10px !important;
        padding: 16px 20px !important;
    }
    [data-testid="stMetricLabel"] p  { color: #aaaaaa !important; font-size: 12px !important; }
    [data-testid="stMetricValue"]    { color: #00d4ff !important; font-size: 26px !important; font-weight: 600 !important; }
    [data-testid="stMetricDelta"]    { color: #00ff88 !important; }

    /* ── Dataframe ── */
    [data-testid="stDataFrame"] { border: 1px solid #1e1e1e; border-radius: 10px; overflow: hidden; }
    .dvn-scroller { background: #0d0d0d !important; }

    /* ── Selectbox / slider ── */
    [data-testid="stSelectbox"] > div > div {
        background: #161616 !important;
        border: 1px solid #2a2a2a !important;
        color: #fff !important;
        border-radius: 8px !important;
    }
    [data-testid="stSlider"] * { color: #00d4ff !important; }

    /* ── Divider ── */
    hr { border-color: #1e1e1e !important; }

    /* ── Headings ── */
    h1 { color: #ffffff !important; font-size: 26px !important; font-weight: 700 !important; letter-spacing: -0.3px; }
    h2 { color: #00d4ff !important; font-size: 17px !important; font-weight: 600 !important; }
    h3 { color: #aaaaaa !important; font-size: 14px !important; }

    /* ── Caption ── */
    .stCaption, small { color: #666666 !important; }

    /* ── Tabs ── */
    [data-testid="stTabs"] button { color: #aaaaaa !important; border-bottom: 2px solid transparent; }
    [data-testid="stTabs"] button[aria-selected="true"] { color: #00d4ff !important; border-bottom: 2px solid #00d4ff; }

    /* ── Scrollbar ── */
    ::-webkit-scrollbar       { width: 6px; height: 6px; }
    ::-webkit-scrollbar-track { background: #0a0a0a; }
    ::-webkit-scrollbar-thumb { background: #2a2a2a; border-radius: 3px; }
    </style>
    """, unsafe_allow_html=True)
