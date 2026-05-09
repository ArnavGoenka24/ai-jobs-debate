"""
The AI Jobs Debate: Perception vs Reality
"""
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

st.set_page_config(page_title="The AI Jobs Debate", page_icon="🤖",
                   layout="wide", initial_sidebar_state="expanded")

# ── Colors ─────────────────────────────────────────────────────────────────────
NEG_COLOR     = "#D62828"
POS_COLOR     = "#2D6A4F"
NEUT_COLOR    = "#6C757D"
REDDIT_ORANGE = "#FF4500"
REDDIT_BLUE   = "#0079D3"
INDEED_BLUE   = "#2164F3"
INDEED_GREEN  = "#00AC85"
CHART_BG      = "#FFFFFF"
CHART_PLOT    = "#F8F9FA"

SUBREDDIT_COLORS = {
    "technology": "#FF4500", "Economics": "#E67700", "jobs": "#B5838D",
    "cscareerquestions": "#0079D3", "Futurology": "#7950F2",
    "datascience": "#2D6A4F", "careerguidance": "#0CA678",
    "artificial": "#D6336C", "MachineLearning": "#1971C2",
}
COUNTRY_COLORS = {
    "United States": "#2164F3", "United Kingdom": "#D62828",
    "Canada": "#E67700", "Australia": "#2D6A4F", "France": "#7950F2",
    "Germany": "#F59F00", "Ireland": "#0CA678", "Italy": "#D6336C",
    "Netherlands": "#1971C2",
}

def add_vline_safe(fig, date_str, label, y_pos=0.95, color=NEUT_COLOR):
    """Universal vline that works on any chart type and plotly version."""
    ts = int(pd.Timestamp(date_str).value // 1_000_000)
    fig.add_shape(type="line", x0=ts, x1=ts, y0=0, y1=1,
                  yref="paper", xref="x",
                  line=dict(dash="dot", color=color, width=1.5))
    fig.add_annotation(x=ts, y=y_pos, yref="paper",
                       text=label, showarrow=False,
                       xanchor="left", xshift=4,
                       font=dict(size=10, color="#495057"),
                       bgcolor="rgba(255,255,255,0.7)")

def add_vline_px(fig, date_str, label, y_pos=0.95, color=NEUT_COLOR):
    """For px charts using string x-axis."""
    fig.add_shape(type="line", x0=date_str, x1=date_str, y0=0, y1=1,
                  yref="paper", line=dict(dash="dot", color=color, width=1.5))
    fig.add_annotation(x=date_str, y=y_pos, yref="paper",
                       text=label, showarrow=False,
                       xanchor="left", xshift=4,
                       font=dict(size=10, color="#495057"),
                       bgcolor="rgba(255,255,255,0.7)")

# ── CSS ────────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    /* ── Base ── */
    .stApp { background-color: #EAECF0 !important; color: #1C1C1C !important; }
    .main  { background-color: #EAECF0 !important; }
    /* Equal height columns */
    [data-testid="column"] { display: flex !important; flex-direction: column !important; }
    [data-testid="column"] > div { flex: 1 !important; }
    [data-testid="column"] > div > div { height: 100% !important; }
    .block-container { padding-top: 1.5rem; max-width: 1200px; }

    /* ── Force all text dark ── */
    p, span, label, div, h1, h2, h3, h4, h5, h6, li { color: #1C1C1C !important; }

    /* ── Sidebar ── */
    section[data-testid="stSidebar"] {
        background: linear-gradient(160deg, #1A1A2E 0%, #16213E 60%, #0F3460 100%) !important;
        border-right: none !important;
    }
    section[data-testid="stSidebar"] * { color: #FFFFFF !important; }
    section[data-testid="stSidebar"] .stRadio label { color: #FFFFFF !important; font-size: 0.92rem !important; font-weight: 500 !important; }
    section[data-testid="stSidebar"] .stRadio label p { color: #FFFFFF !important; }
    section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p { color: #CCCCCC !important; }
    section[data-testid="stSidebar"] hr { border-color: rgba(255,255,255,0.15) !important; }
    section[data-testid="stSidebar"] .stCaption p { color: #AAAAAA !important; }

    /* ── Radio buttons ── */
    .stRadio label { color: #1C1C1C !important; }
    .stRadio label p { color: #1C1C1C !important; }

    /* ── Tabs ── */
    .stTabs [data-baseweb="tab-list"] { background-color: #FFFFFF !important; border-bottom: 2px solid #DEE2E6 !important; border-radius: 8px 8px 0 0; padding: 0 8px; }
    .stTabs [data-baseweb="tab"] { color: #6C757D !important; font-weight: 500 !important; background: transparent !important; }
    .stTabs [aria-selected="true"] { color: #FF4500 !important; font-weight: 700 !important; border-bottom: 3px solid #FF4500 !important; }
    .stTabs [data-baseweb="tab"] p { color: inherit !important; }
    .stTabs [data-baseweb="tab-panel"] { background: #FFFFFF !important; border-radius: 0 0 10px 10px; padding: 16px; box-shadow: 0 2px 8px rgba(0,0,0,0.08); }

    /* ── Selectbox ── */
    .stSelectbox label p { color: #1C1C1C !important; }
    [data-baseweb="select"] { background-color: #FFFFFF !important; }
    [data-baseweb="select"] * { color: #1C1C1C !important; }

    /* ── Slider ── */
    .stSlider label p { color: #1C1C1C !important; }

    /* ── Metrics ── */
    [data-testid="metric-container"] {
        background: #FFFFFF !important; border-radius: 10px !important;
        padding: 14px 18px !important; box-shadow: 0 2px 6px rgba(0,0,0,0.08) !important;
        border-top: 3px solid #FF4500 !important;
    }
    [data-testid="metric-container"] label { color: #6C757D !important; font-size: 0.82rem !important; }
    [data-testid="metric-container"] [data-testid="stMetricValue"] { color: #1C1C1C !important; font-weight: 700 !important; }

    /* ── Expanders ── */
    .streamlit-expanderHeader { color: #1C1C1C !important; background: #FFFFFF !important; border-radius: 8px !important; }
    .streamlit-expanderHeader p { color: #1C1C1C !important; }
    .streamlit-expanderContent { background: #FFFFFF !important; color: #1C1C1C !important; }

    /* ── Multiselect ── */
    .stMultiSelect label p { color: #1C1C1C !important; }

    /* ── Captions ── */
    [data-testid="stCaptionContainer"] p { color: #6C757D !important; }

    /* ── Page header accent bars ── */
    .reddit-page-header {
        background: linear-gradient(135deg, #FF4500 0%, #FF6534 100%);
        border-radius: 12px; padding: 20px 28px; margin-bottom: 20px;
        box-shadow: 0 4px 12px rgba(255,69,0,0.25);
    }
    .reddit-page-header h1 { color: #FFFFFF !important; margin: 0; font-size: 1.8rem; }
    .reddit-page-header p  { color: rgba(255,255,255,0.85) !important; margin: 4px 0 0 0; font-size: 0.9rem; }

    .indeed-page-header {
        background: linear-gradient(135deg, #2164F3 0%, #0CA678 100%);
        border-radius: 12px; padding: 20px 28px; margin-bottom: 20px;
        box-shadow: 0 4px 12px rgba(33,100,243,0.25);
    }
    .indeed-page-header h1 { color: #FFFFFF !important; margin: 0; font-size: 1.8rem; }
    .indeed-page-header p  { color: rgba(255,255,255,0.85) !important; margin: 4px 0 0 0; font-size: 0.9rem; }

    .neutral-page-header {
        background: linear-gradient(135deg, #2C3E6B 0%, #354F8C 100%);
        border-radius: 12px; padding: 20px 28px; margin-bottom: 20px;
        box-shadow: 0 4px 12px rgba(44,62,107,0.2);
    }
    .neutral-page-header h1 { color: #FFFFFF !important; margin: 0; font-size: 1.8rem; }
    .neutral-page-header p  { color: rgba(255,255,255,0.85) !important; margin: 4px 0 0 0; font-size: 0.9rem; }

    /* ── Cards ── */
    .stat-card {
        background: #FFFFFF; border-radius: 10px; padding: 16px 20px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08); border-top: 4px solid #FF4500;
        height: 90px; display: flex; flex-direction: column; justify-content: center;
    }
    .stat-card.indeed { border-top-color: #2164F3; }
    .stat-value { font-size: 1.8rem; font-weight: 800; color: #1C1C1C !important; margin: 0; line-height: 1.1; }
    .stat-label { font-size: 0.80rem; color: #6C757D !important; margin: 0; margin-top: 4px; }

    .story-box {
        background: #FFFFFF; border-radius: 10px; padding: 16px 22px;
        box-shadow: 0 2px 6px rgba(0,0,0,0.07); margin-bottom: 14px;
        border-left: 4px solid #EAECF0;
    }
    .story-box p { color: #343A40 !important; font-size: 0.92rem; line-height: 1.75; margin: 0 0 10px 0; }
    .story-box p:last-child { margin-bottom: 0; }

    .finding-card {
        background: #FFFFFF; border-radius: 10px; padding: 20px 22px;
        margin-bottom: 12px; box-shadow: 0 2px 6px rgba(0,0,0,0.07);
        border-left: 5px solid #D62828; height: 200px; overflow: hidden;
    }
    .finding-card.pos  { border-left-color: #2D6A4F; background: #F8FFF9; }
    .finding-card.purp { border-left-color: #7950F2; background: #F9F7FF; }
    .finding-card h4 { color: #1C1C1C !important; margin-top: 10px; }
    .finding-card p  { color: #495057 !important; }

    .tag { display: inline-block; padding: 3px 12px; border-radius: 20px;
        font-size: 0.72rem; font-weight: 700; letter-spacing: 0.05em; text-transform: uppercase; }
    .tag-r { background: #FFE8D9; color: #BF4E30 !important; }
    .tag-g { background: #D3F9D8; color: #1B5E20 !important; }
    .tag-b { background: #D0EBFF; color: #1864AB !important; }
    .tag-p { background: #E5DBFF; color: #5F3DC4 !important; }

    .contrast-box {
        background: linear-gradient(135deg, #EBF4FF 0%, #F0FFF4 100%);
        border-radius: 10px; padding: 18px 24px;
        border-left: 5px solid #2164F3; margin-bottom: 14px;
        box-shadow: 0 2px 6px rgba(33,100,243,0.1);
    }
    .contrast-box p { color: #1A1A1A !important; font-size: 0.92rem; line-height: 1.75; margin: 0 0 10px 0; }
    .contrast-box p:last-child { margin-bottom: 0; }

    .sidebar-title { font-size: 1.05rem; font-weight: 800; color: #FFFFFF !important; }
</style>
""", unsafe_allow_html=True)

# ── Data ───────────────────────────────────────────────────────────────────────
def read_file(path_stem):
    """Read CSV or Excel, whichever exists."""
    import os
    for ext in [".csv", ".xlsx"]:
        path = path_stem + ext
        if os.path.exists(path):
            if ext == ".csv":
                return pd.read_csv(path, parse_dates=True)
            else:
                return pd.read_excel(path)
    raise FileNotFoundError(f"Could not find {path_stem}.csv or {path_stem}.xlsx")

@st.cache_data
def load_data():
    ai_df    = read_file("data/indeedAI_clean")
    total_df = read_file("data/TotalIndeed_clean")
    if "date" in ai_df.columns:    ai_df["date"]    = pd.to_datetime(ai_df["date"])
    if "date" in total_df.columns: total_df["date"] = pd.to_datetime(total_df["date"])
    return ai_df, total_df

@st.cache_data
def load_scored(_reddit_daily):
    """Derive posts_s and comments_s from reddit_daily for avg by subreddit and distribution charts."""
    posts_s    = _reddit_daily[_reddit_daily["type"]=="posts"][["date","subreddit","daily_sentiment_score"]].copy()
    comments_s = _reddit_daily[_reddit_daily["type"]=="comments"][["date","subreddit","daily_sentiment_score"]].copy()
    posts_s    = posts_s.rename(columns={"date":"created_utc","daily_sentiment_score":"sentiment"})
    comments_s = comments_s.rename(columns={"date":"created_utc","daily_sentiment_score":"sentiment"})
    return posts_s, comments_s

@st.cache_data
def load_combined_inputs():
    reddit = read_file("data/reddit_daily_sentiment_all")
    indeed = read_file("data/indeed_daily_2025")
    if "date" in reddit.columns: reddit["date"] = pd.to_datetime(reddit["date"])
    if "date" in indeed.columns: indeed["date"] = pd.to_datetime(indeed["date"])
    return reddit, indeed

@st.cache_data
def build_indeed(_ai_df, _total_df):
    ai = _ai_df.copy()
    ai["month"] = ai["date"].dt.to_period("M")
    ai_m = ai.groupby(["country","month"])["ai_share_pct"].mean().reset_index()
    ai_m["month_dt"] = ai_m["month"].dt.to_timestamp()
    tot = _total_df.copy()
    tot["month"] = tot["date"].dt.to_period("M")
    tot_m = tot.groupby(["country","month"])["job_index"].mean().reset_index()
    tot_m["month_dt"] = tot_m["month"].dt.to_timestamp()
    combined = pd.merge(ai_m, tot_m, on=["country","month"], how="inner")
    combined["month_dt"] = combined["month_dt_x"]
    return combined.drop(columns=["month_dt_x","month_dt_y"])

@st.cache_data
def build_corr_data(_reddit, _indeed):
    """Reproduce exact findings using same method as CombinedAnalysisFinal.ipynb"""
    us = _indeed[_indeed["country"]=="United States"][["date","ai_share_pct"]].copy()
    TECH = ["artificial","MachineLearning","datascience","technology"]

    def get_weekly_merged(reddit_cut, lag=0):
        reddit_cut = reddit_cut.copy()
        reddit_cut["week"] = reddit_cut["date"].dt.to_period("W")
        rw = reddit_cut.groupby("week")["daily_sentiment_score"].mean().reset_index()
        rw["date"] = rw["week"].dt.to_timestamp()
        uw = us.copy()
        uw["week"] = uw["date"].dt.to_period("W")
        uw = uw.groupby("week")["ai_share_pct"].mean().reset_index()
        uw["date"] = uw["week"].dt.to_timestamp()
        merged = rw.merge(uw[["date","ai_share_pct"]], on="date", how="inner")
        if lag != 0:
            merged["ai_share_pct"] = merged["ai_share_pct"].shift(lag)
            merged = merged.dropna()
        return merged

    def get_lag_sweep(reddit_cut):
        reddit_cut = reddit_cut.copy()
        reddit_cut["week"] = reddit_cut["date"].dt.to_period("W")
        rw = reddit_cut.groupby("week")["daily_sentiment_score"].mean().reset_index()
        rw["date"] = rw["week"].dt.to_timestamp()
        uw = us.copy()
        uw["week"] = uw["date"].dt.to_period("W")
        uw = uw.groupby("week")["ai_share_pct"].mean().reset_index()
        uw["date"] = uw["week"].dt.to_timestamp()
        merged = rw.merge(uw[["date","ai_share_pct"]], on="date", how="inner")
        results = []
        for lag in range(-8, 9):
            if lag < 0:
                r = merged["ai_share_pct"].shift(-lag).corr(merged["daily_sentiment_score"])
            else:
                r = merged["ai_share_pct"].corr(merged["daily_sentiment_score"].shift(-lag))
            results.append({"lag": lag, "r": round(r, 3)})
        return pd.DataFrame(results)

    base  = get_weekly_merged(_reddit[_reddit["type"]=="posts"], lag=0)
    tech  = get_weekly_merged(_reddit[_reddit["subreddit"].isin(TECH) & (_reddit["type"]=="combined")], lag=5)
    econ  = get_weekly_merged(_reddit[(_reddit["subreddit"]=="Economics") & (_reddit["type"]=="combined")], lag=6)
    tech_lags = get_lag_sweep(_reddit[_reddit["subreddit"].isin(TECH) & (_reddit["type"]=="combined")])
    econ_lags = get_lag_sweep(_reddit[(_reddit["subreddit"]=="Economics") & (_reddit["type"]=="combined")])
    return base, tech, econ, tech_lags, econ_lags

@st.cache_data
def build_weekly_for_explorer(_ai_df):
    us = _ai_df[_ai_df["country"]=="United States"].copy()
    us["week"] = us["date"].dt.to_period("W")
    us_wk = us.groupby("week")["ai_share_pct"].mean().reset_index()
    return us_wk

# ── Load ───────────────────────────────────────────────────────────────────────
ai_df, total_df            = load_data()
reddit_daily, indeed_daily = load_combined_inputs()
posts_s, comments_s        = load_scored(reddit_daily)
combined_indeed   = build_indeed(ai_df, total_df)
base_m, tech_m, econ_m, tech_lags, econ_lags = build_corr_data(reddit_daily, indeed_daily)
us_wk             = build_weekly_for_explorer(ai_df)

TECH_SUBS   = ["artificial","MachineLearning","datascience","technology"]
CAREER_SUBS = ["jobs","cscareerquestions","careerguidance"]
ALL_SUBS    = list(SUBREDDIT_COLORS.keys())

# ── Sidebar ────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown('<p class="sidebar-title">🤖 AI Jobs Debate</p>', unsafe_allow_html=True)
    st.caption("Perception vs Reality")
    st.divider()
    page = st.radio("Navigate to", [
        "Overview", "Reddit Sentiment", "Indeed Hiring",
        "Correlation Analysis", "Methodology"
    ])
    st.divider()
    st.caption("9,215 Reddit posts · 38,126 comments")
    st.caption("9 subreddits · 9 countries")
    st.caption("Reddit: 2025 · Indeed: 2019 to 2026")
    st.divider()
    st.caption("Arnav Goenka · Columbia University · 2026")

# ── Helper ─────────────────────────────────────────────────────────────────────
def scatter_trend(df, xcol, ycol, dot_color, xlabel, ylabel, height=380):
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=df[xcol], y=df[ycol], mode="markers", name="Weekly data point",
        marker=dict(color=dot_color, size=10, opacity=0.8, line=dict(width=1, color="white"))
    ))
    m, b = np.polyfit(df[xcol], df[ycol], 1)
    xr = np.linspace(df[xcol].min(), df[xcol].max(), 100)
    r  = df[ycol].corr(df[xcol])
    fig.add_trace(go.Scatter(
        x=xr, y=m*xr+b, mode="lines", name=f"Trend (r = {r:.3f})",
        line=dict(color="#343A40", width=2.5, dash="dash")
    ))
    fig.update_layout(
        template="plotly_white", paper_bgcolor=CHART_BG, plot_bgcolor=CHART_PLOT,
        xaxis_title=xlabel, yaxis_title=ylabel,
        height=height, margin=dict(t=30, b=50, l=70, r=20),
        legend=dict(orientation="h", yanchor="bottom", y=1.01, x=0)
    )
    return fig, r


# ══════════════════════════════════════════════════════════════════════════════
# OVERVIEW
# ══════════════════════════════════════════════════════════════════════════════
if page == "Overview":
    st.markdown('<div class="neutral-page-header"><h1>The AI Jobs Debate: Perception vs Reality</h1><p>Do shifts in public AI sentiment on Reddit correspond with structural changes in AI hiring demand?</p></div>', unsafe_allow_html=True)

    c1,c2,c3,c4,c5 = st.columns(5)
    for col, val, label, cls in [
        (c1,"9,215","Reddit Posts",""),
        (c2,"38,126","Reddit Comments",""),
        (c3,"23,292","Indeed Job Records","indeed"),
        (c4,"9","Subreddits and Countries","indeed"),
        (c5,"7 yrs","Indeed Coverage","indeed"),
    ]:
        with col:
            st.markdown(f'<div class="stat-card {cls}"><p class="stat-value">{val}</p><p class="stat-label">{label}</p></div>', unsafe_allow_html=True)

    st.divider()
    st.markdown("### What This Study Is About")
    st.markdown("""
    <div class="story-box">
    <p>Every week, millions of people head to Reddit to ask a version of the same question:
    <em>Is AI coming for my job?</em> Some are anxious tech workers whose job descriptions are
    filling with AI requirements they do not yet have. Some are economics students who see rising
    AI demand as a sign of productivity and growth. Some are fresh graduates who cannot land an
    entry-level role that claims to need five years of AI experience.</p>
    <p>At the same time, Indeed's Hiring Lab has been quietly recording every job posting that
    mentions AI as a required skill across nine countries since 2019. By 2025, AI hiring share
    in the US had more than doubled its pre-pandemic baseline, yet total job postings had returned
    to roughly the same level as February 2020. Employers are not creating more jobs because of AI.
    They are raising the bar for the ones that already exist.</p>
    <p>This project sits these two datasets side by side and asks: does what people feel on Reddit
    actually track what employers are doing on Indeed? The answer depends entirely on which
    community you are looking at.</p>
    </div>
    """, unsafe_allow_html=True)

    st.divider()
    st.markdown("### The Four Core Findings")
    col_l, col_r = st.columns(2)
    with col_l:
        st.markdown("""
        <div class="finding-card">
            <span class="tag tag-r">Overall Signal</span>
            <h4 style="margin-top:10px">The whole of Reddit leans negative</h4>
            <p style="color:#495057;font-size:0.9rem;line-height:1.6;">
            Across all 9 subreddits, weeks with higher AI hiring share on Indeed tended to have
            lower average Reddit post sentiment. Weak but consistent across all 53 weeks of 2025.</p>
            <p style="color:#D62828;font-weight:700;font-size:1.1rem;margin:8px 0 0 0">r = -0.311 &nbsp;·&nbsp; No lag</p>
        </div>
        <div class="finding-card">
            <span class="tag tag-r">Fear Signal</span>
            <h4 style="margin-top:10px">Tech communities feel it 5 weeks later</h4>
            <p style="color:#495057;font-size:0.9rem;line-height:1.6;">
            r/artificial, r/MachineLearning, r/datascience, r/technology. Practitioners process
            the hiring signal over about five weeks through news and job hunting, then their
            sentiment drops.</p>
            <p style="color:#D62828;font-weight:700;font-size:1.1rem;margin:8px 0 0 0">r = -0.304 &nbsp;·&nbsp; 5-week lag</p>
        </div>
        """, unsafe_allow_html=True)
    with col_r:
        st.markdown("""
        <div class="finding-card pos">
            <span class="tag tag-g">Opportunity Signal</span>
            <h4 style="margin-top:10px">r/Economics moves with hiring data</h4>
            <p style="color:#495057;font-size:0.9rem;line-height:1.6;">
            The only positive correlation. When AI hiring surges on Indeed, r/Economics combined
            sentiment tends to rise six weeks later. Note: r/Economics posts are actually the
            most negative of any subreddit on average. But their <em>movement over time</em>
            tracks the hiring signal positively.</p>
            <p style="color:#2D6A4F;font-weight:700;font-size:1.1rem;margin:8px 0 0 0">r = +0.416 &nbsp;·&nbsp; 6-week lag</p>
        </div>
        <div class="finding-card purp">
            <span class="tag tag-p">Structural Shift</span>
            <h4 style="margin-top:10px">AI hiring grew while total jobs flatlined</h4>
            <p style="color:#495057;font-size:0.9rem;line-height:1.6;">
            US AI hiring share surged to 228.8% of its Feb 2020 baseline. Total job postings
            returned to about 100%. The market is adding AI requirements to existing jobs,
            not creating new ones.</p>
            <p style="color:#7950F2;font-weight:700;font-size:1.1rem;margin:8px 0 0 0">+228.8% AI share &nbsp;·&nbsp; ~100% total jobs</p>
        </div>
        """, unsafe_allow_html=True)

    st.divider()
    st.markdown("### The Central Contrast")
    st.markdown("""
    <div class="contrast-box">
    <p>Tech practitioners and economists are looking at identical labor market data and reaching
    different conclusions. For a software engineer, more AI in job postings means their current
    skills may not be enough tomorrow. For an economist, the same data signals that firms are
    investing in productivity, which is historically good for growth.</p>
    <p>The 5 to 6 week delay before either community reacts is also meaningful. Reddit does not
    respond to hiring reports in real time. It takes about five to six weeks for labor market
    data to travel through news articles, LinkedIn posts, and peer conversations before it shows
    up as a measurable shift in how people write on Reddit.</p>
    </div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# REDDIT SENTIMENT
# ══════════════════════════════════════════════════════════════════════════════
elif page == "Reddit Sentiment":
    st.markdown('<div class="reddit-page-header"><h1>Reddit Sentiment Analysis</h1><p>VADER compound scores across 9 subreddits · Jan to Dec 2025</p></div>', unsafe_allow_html=True)

    tab1, tab2, tab3, tab4 = st.tabs(["Average by Community", "Over Time", "What Reddit Talks About", "Topics and Themes"])

    with tab1:
        st.markdown("### Which communities are most positive or negative about AI and jobs?")
        st.markdown("""
        <div class="story-box">
        <p>The chart below shows the average VADER sentiment score for each subreddit, for posts
        (orange) and comments (blue) separately. Higher bars mean more positive or constructive
        tone on average. r/Economics stands out: its posts are the most negative of any subreddit
        (the only one below zero), yet its comments sit in the middle of the pack. This split
        reflects a community that posts cautiously but discusses with more nuance.</p>
        </div>
        """, unsafe_allow_html=True)

        avg_data = []
        for sub in ALL_SUBS:
            pm = posts_s[posts_s["subreddit"]==sub]["sentiment"].mean()
            cm = comments_s[comments_s["subreddit"]==sub]["sentiment"].mean()
            avg_data.append({"subreddit": f"r/{sub}", "Posts": round(pm,3), "Comments": round(cm,3)})
        avg_df = pd.DataFrame(avg_data).sort_values("Posts")

        fig = go.Figure()
        fig.add_trace(go.Bar(
            y=avg_df["subreddit"], x=avg_df["Posts"], name="Posts",
            orientation="h", marker_color=REDDIT_ORANGE, opacity=0.9,
            text=avg_df["Posts"].apply(lambda x: f"{x:+.3f}"), textposition="outside"
        ))
        fig.add_trace(go.Bar(
            y=avg_df["subreddit"], x=avg_df["Comments"], name="Comments",
            orientation="h", marker_color=REDDIT_BLUE, opacity=0.7,
            text=avg_df["Comments"].apply(lambda x: f"{x:+.3f}"), textposition="outside"
        ))
        fig.add_shape(type="line", x0=0, x1=0, y0=-0.5, y1=len(avg_df)-0.5,
                      line=dict(color="#343A40", width=1.5))
        fig.add_annotation(x=0, y=len(avg_df)-0.3, text="Neutral (0)",
                           showarrow=False, xanchor="left", xshift=4,
                           font=dict(size=10, color="#343A40"))
        fig.update_layout(
            barmode="group", template="plotly_white",
            paper_bgcolor=CHART_BG, plot_bgcolor=CHART_PLOT,
            xaxis_title="Average VADER Sentiment Score  (negative = more anxious, positive = more optimistic)",
            height=430, margin=dict(t=20, b=50, l=180, r=100),
            legend=dict(orientation="h", yanchor="bottom", y=1.01)
        )
        st.plotly_chart(fig, use_container_width=True)

        col1, col2, col3 = st.columns(3)
        with col1:
            st.markdown("""
            <div class="story-box">
            <span class="tag tag-r">Most Anxious Posts</span>
            <h4 style="margin-top:8px">r/Economics and r/technology</h4>
            <p style="color:#495057;font-size:0.88rem;line-height:1.6;">
            r/Economics has the only negative average post score in the dataset (-0.04).
            r/technology sits just above zero. These communities post cautiously and analytically
            about AI's impact on jobs, framing it as a risk or structural concern rather than
            an opportunity.</p>
            </div>""", unsafe_allow_html=True)
        with col2:
            st.markdown("""
            <div class="story-box">
            <span class="tag tag-g">Most Optimistic</span>
            <h4 style="margin-top:8px">r/careerguidance and r/datascience</h4>
            <p style="color:#495057;font-size:0.88rem;line-height:1.6;">
            These sit highest for both posts and comments. Data scientists who build AI tools
            view rising demand as skill validation. r/careerguidance reflects its role as a
            supportive space where people actively help each other navigate career decisions
            with AI as a tool, not a threat.</p>
            </div>""", unsafe_allow_html=True)
        with col3:
            st.markdown("""
            <div class="story-box">
            <span class="tag tag-b">Most Polarized</span>
            <h4 style="margin-top:8px">r/jobs</h4>
            <p style="color:#495057;font-size:0.88rem;line-height:1.6;">
            r/jobs sits in the middle but contains the widest range of individual opinions.
            It mixes recent graduates who used AI to land roles, mid-career professionals
            worried about automation, and laid-off workers struggling to get callbacks.
            AI means entirely different things depending on where you sit in your career.</p>
            </div>""", unsafe_allow_html=True)

    with tab2:
        st.markdown("### How did community sentiment shift month by month in 2025?")
        st.markdown("""
        <div class="story-box">
        <p>Select any subreddits below to compare how monthly average sentiment moved across 2025.
        Communities that dip tend to coincide with major tech layoff announcements or AI product
        launches that triggered anxiety in that specific community.</p>
        </div>
        """, unsafe_allow_html=True)

        sub_sel = st.multiselect("Subreddits to compare", options=ALL_SUBS,
            default=["technology","Economics","datascience","jobs"],
            format_func=lambda x: f"r/{x}")
        src_sel = st.radio("Content type", ["Posts","Comments","Combined"], horizontal=True)

        df_t = {"Posts":posts_s,"Comments":comments_s,
                "Combined":pd.concat([posts_s,comments_s])}[src_sel].copy()
        df_t["month"] = df_t["created_utc"].dt.to_period("M").dt.to_timestamp()
        monthly = df_t[df_t["subreddit"].isin(sub_sel)].groupby(
            ["month","subreddit"])["sentiment"].mean().reset_index()
        monthly["label"] = "r/" + monthly["subreddit"]

        fig = px.line(monthly, x="month", y="sentiment", color="label",
                      color_discrete_map={"r/"+k:v for k,v in SUBREDDIT_COLORS.items()},
                      markers=True)
        fig.add_shape(type="line", x0=monthly["month"].min(), x1=monthly["month"].max(),
                      y0=0, y1=0, line=dict(dash="dot", color=NEUT_COLOR, width=1.5))
        fig.add_annotation(x=monthly["month"].max(), y=0, text="Neutral (0)",
                           showarrow=False, xanchor="right",
                           font=dict(size=10, color=NEUT_COLOR))
        fig.update_layout(
            template="plotly_white", paper_bgcolor=CHART_BG, plot_bgcolor=CHART_PLOT,
            xaxis_title="Month", yaxis_title="Average VADER Score",
            height=420, legend_title="Subreddit", margin=dict(t=20, b=50)
        )
        st.plotly_chart(fig, use_container_width=True)


    with tab3:
        st.markdown("### What words and phrases appear most in Reddit discussions about AI and jobs?")
        st.markdown(
            '<div class="story-box"><p>'
            'The charts below show the most frequent words, bigrams, and trigrams across all 9 subreddits. '
            'Each chart shows two versions side by side: the left chart keeps the original search keywords '
            'so you can see how dominant they are, and the right chart removes them entirely to reveal '
            'what communities are actually discussing underneath.'
            '</p></div>', unsafe_allow_html=True)

        ngram_sel  = st.radio("View", ["Single words", "2-word phrases", "3-word phrases"], horizontal=True)
        source_sel = st.radio("Source", ["Combined", "Posts only", "Comments only"], horizontal=True, key="ngram_source")

        ngram_map = {
            "Single words":    {("Combined","01"),("Posts only","02"),("Comments only","03")},
            "2-word phrases":   {("Combined","04"),("Posts only","05"),("Comments only","06")},
            "3-word phrases":  {("Combined","07"),("Posts only","08"),("Comments only","09")},
        }
        prefix_map = {(n,s):p for n,pairs in [
            ("Single words",   [("Combined","01"),("Posts only","02"),("Comments only","03")]),
            ("2-word phrases",  [("Combined","04"),("Posts only","05"),("Comments only","06")]),
            ("3-word phrases", [("Combined","07"),("Posts only","08"),("Comments only","09")]),
        ] for s,p in pairs}

        prefix = prefix_map.get((ngram_sel, source_sel), "01")
        label_map = {"01":"wordfreq_combined","02":"wordfreq_posts","03":"wordfreq_comments",
                     "04":"bigrams_combined","05":"bigrams_posts","06":"bigrams_comments",
                     "07":"trigrams_combined","08":"trigrams_posts","09":"trigrams_comments"}
        fname = f"charts/reddit/{prefix}_{label_map[prefix]}.png"
        try:
            st.image(fname, use_container_width=True)
        except Exception:
            st.warning(f"Chart not found: {fname}")

        st.markdown("""
        <div class="story-box">
        <p><strong>What to notice:</strong> With search keywords included (left), "ai" and "job" dominate
        simply because they were our search terms. With keywords removed (right), the organic vocabulary
        reveals actual concerns: "entry level", "data science", "software engineer", "work life balance",
        "dot com bubble". The community is not just talking about AI and jobs in the abstract.
        It is talking about career stages, historical analogies, and practical survival strategies.</p>
        </div>
        """, unsafe_allow_html=True)

    with tab4:
        st.markdown("### What themes emerge within each sentiment group?")
        st.markdown(
            '<div class="story-box"><p>'
            'The word clouds and LDA topic charts below go one level deeper than sentiment scores. '
            'They show what each community is specifically discussing when it is being negative or positive. '
            'The four subsets are: tech and economics communities when negative, data science and career communities '
            'when positive, and r/jobs split into positive and negative halves.'
            '</p></div>', unsafe_allow_html=True)

        theme_sel = st.radio("View", ["Word Clouds", "LDA Topics"], horizontal=True)

        if theme_sel == "Word Clouds":
            st.image("charts/reddit/wordclouds_sentiment_subsets.png", use_container_width=True)
            st.markdown("""
            <div class="story-box">
            <p><strong>Tech/Econ Negative (red):</strong> bubble, model, tech, data, nvidia, google, openai.
            Negative discourse centres on specific companies and the dot-com bubble analogy, not abstract fear.</p>
            <p><strong>DataScience/Career Positive (green):</strong> role, career, data, science, experience, advice.
            Optimistic communities talk about building skills and navigating career paths, not about AI itself.</p>
            <p><strong>Jobs Positive (blue):</strong> offer, role, interview, resume, pay. Active job hunting success stories.</p>
            <p><strong>Jobs Negative (orange):</strong> interview, experience, applying, month, position. The grind of a difficult search.</p>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.image("charts/reddit/lda_topics.png", use_container_width=True)
            st.markdown("""
            <div class="story-box">
            <p><strong>How to read this:</strong> Each row is one topic discovered by LDA. The words on each bar
            are the strongest signals for that topic. Topics within the same subset are distinct themes that
            co-occur in that community's discourse. LDA finds these patterns without being told what to look for.</p>
            <p><strong>Key insight:</strong> Tech/Econ Negative topics include corporate names (nvidia, meta, google, anthropic),
            policy terms (government, ban, china), and market language (bubble, risk). This confirms that negative
            AI discourse is embedded in broader economic and geopolitical anxiety, not just job replacement fear.</p>
            </div>
            """, unsafe_allow_html=True)

        st.divider()
        st.markdown("### Stop words removed from analysis")
        st.markdown(
            '<div class="story-box"><p>'
            'These words were filtered out before building word clouds and LDA topics. They fall into three groups: '
            'standard English stop words (the, is, at), generic Reddit meta-language (upvote, mod, karma, deleted), '
            'and query keywords that were used to fetch the data in the first place (ai, job, hiring, market). '
            'Removing query keywords is essential: without this step, every chart would just show '
            'the search terms themselves rather than what communities organically discuss.'
            '</p></div>', unsafe_allow_html=True)

        stop_cols = st.columns(3)
        with stop_cols[0]:
            st.markdown("**Search query keywords**")
            st.code("ai, job, jobs, hiring, hire\nautomation, automate, layoff\nlayoffs, market, employment\nemploy, replace, replacing\nmachine, learning")
        with stop_cols[1]:
            st.markdown("**Reddit meta-language and slang**")
            st.code("reddit, sub, subreddit, mod\nupvote, downvote, karma, flair\ndeleted, removed, bot, repost\nop, edit, thread, crosspost\ngonna, wanna, gotta, kinda\nyeah, yep, nope, ok, okay\nlol, lmao, omg, wtf, tbh\nimo, imho, irl, afaik, tldr\neli5, fwiw, iirc, ngl, smh\nbruh, hey, hi, hello\nwa, ha, wo, ca, nt, em\nna, gon, wan, ta, ve, re, ll, da")
        with stop_cols[2]:
            st.markdown("**Generic English noise**")
            st.code("like, think, know, get, go\nwould, could, want, use, make\nsee, say, come, take, give\nlook, let, put, keep, try\nask, tell, feel, seem, find\nneed, start, help, using\npeople, one, thing, something\nway, time, lot, back, point\nday, part, place, stuff, bit\ngood, well, really, actually\nstill, also, even, much, many\nright, better, mean, new, big\nlong, hard, easy, already\nplease, thank, thanks, sorry\nwelcome, agree, exactly\nbasically, literally, probably\nauto-mod fragments: action,\nperform, automatic, contact,\nrule, compose, sitewide")


# ══════════════════════════════════════════════════════════════════════════════
# INDEED HIRING
# ══════════════════════════════════════════════════════════════════════════════
elif page == "Indeed Hiring":
    st.markdown('<div class="indeed-page-header"><h1>Indeed Hiring Lab Analysis</h1><p>What is actually happening in the labor market? Seven years of data across 9 countries.</p></div>', unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs(["US Deep Dive", "Global Patterns", "Country Comparison"])

    with tab1:
        st.markdown("### The US labor market: a story in five acts.")
        st.markdown("""
        <div class="story-box">
        <p>The chart below tracks two things at once. The blue line is the share of US job postings
        on Indeed that require AI skills. The green dashed line is the total volume of US job
        postings, indexed to 100 at February 2020. When both lines move together, AI hiring is
        riding the broader market. When they split apart, something structural is happening.</p>
        </div>
        """, unsafe_allow_html=True)

        us = combined_indeed[combined_indeed["country"]=="United States"].sort_values("month_dt")

        # Normalize both to Feb 2020 = 100 for same-scale comparison
        base_date = pd.Timestamp("2020-02-01")
        us_base = us[us["month_dt"] >= base_date].copy()
        ai_base_val  = us_base[us_base["month_dt"] == us_base["month_dt"].min()]["ai_share_pct"].values
        ai_base_val  = ai_base_val[0] if len(ai_base_val) > 0 else us_base["ai_share_pct"].iloc[0]
        us_base = us_base.copy()
        us_base["ai_normalized"] = (us_base["ai_share_pct"] / ai_base_val) * 100

        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=us_base["month_dt"], y=us_base["ai_normalized"],
            name="AI Hiring Share (normalized)", line=dict(color=INDEED_BLUE, width=3)
        ))
        fig.add_trace(go.Scatter(
            x=us_base["month_dt"], y=us_base["job_index"],
            name="Total Job Postings (Feb 2020 = 100)", line=dict(color=INDEED_GREEN, width=2.5, dash="dash")
        ))

        for date_str, label, ypos in [
            ("2020-03-01","COVID Crash",0.97),
            ("2021-01-01","Post-COVID Boom",0.88),
            ("2022-11-30","ChatGPT Launch",0.97),
            ("2023-07-01","Great Divergence",0.88),
        ]:
            add_vline_px(fig, date_str, label, y_pos=ypos)

        fig.update_layout(
            template="plotly_white", paper_bgcolor=CHART_BG, plot_bgcolor=CHART_PLOT,
            height=470, margin=dict(t=40,b=50),
            yaxis_title="Index (Feb 2020 = 100)  —  both series on the same scale",
            legend=dict(orientation="h", yanchor="bottom", y=1.02)
        )
        st.plotly_chart(fig, use_container_width=True)

        st.markdown("### What each phase means")
        for title, period, text in [
            ("COVID Crash","Early 2020",
             "Total job postings fell to 66.4% of baseline almost overnight. AI hiring share fell less sharply, dropping to 80.8%. Tech-adjacent roles held up better as remote work accelerated."),
            ("Post-COVID Boom","2020 to 2022",
             "Both lines recovered and climbed together, peaking in mid-2022. This was general market growth pulling AI hiring up with it, not a structural shift in AI demand specifically."),
            ("Tech Hiring Freeze","Late 2022 to mid-2023",
             "Interest rates rose. Major tech companies announced layoffs. AI hiring share fell harder than total postings. AI specialists were cut first as companies scaled back experimental projects."),
            ("The Great Divergence","Mid-2023 onwards",
             "After ChatGPT launched in late 2022, something shifted permanently. AI hiring share climbed to 228.8% of its Feb 2020 baseline while total postings returned to roughly 100%. The two lines fully decoupled."),
            ("The Structural Implication","Now",
             "Companies are not creating new jobs because of AI. They are adding AI requirements to jobs that already existed. More is required from fewer total hires. This is what entry-level job seekers on Reddit describe as a closed door."),
        ]:
            with st.expander(f"{title}  ({period})"):
                st.write(text)

    with tab2:
        st.markdown("### AI hiring is global, but not all countries experience it the same way.")
        st.markdown("""
        <div class="story-box">
        <p>Canada and Ireland have far higher AI hiring shares than any other country in the dataset,
        driven by concentrated tech sectors in Toronto and Dublin. France, Italy, and the Netherlands
        show a different pattern: their AI hiring share as a percentage actually fell when overall
        hiring boomed, because general job postings grew faster than AI-specific ones. This is the
        denominator effect, and it is critical for correctly interpreting global variation.</p>
        </div>
        """, unsafe_allow_html=True)

        country_sel = st.multiselect("Countries to compare", options=list(COUNTRY_COLORS.keys()),
            default=["United States","United Kingdom","Canada","Ireland"])
        df_g = combined_indeed[combined_indeed["country"].isin(country_sel)].sort_values("month_dt")

        fig = px.line(df_g, x="month_dt", y="ai_share_pct", color="country",
                      color_discrete_map=COUNTRY_COLORS)
        add_vline_px(fig, "2022-11-30", "ChatGPT launch")
        fig.update_layout(
            template="plotly_white", paper_bgcolor=CHART_BG, plot_bgcolor=CHART_PLOT,
            xaxis_title="Month", yaxis_title="AI Hiring Share (%)",
            height=420, legend_title="Country", margin=dict(t=20,b=50)
        )
        st.plotly_chart(fig, use_container_width=True)

        st.markdown("### Two types of markets: adoption vs denominator effect")
        corr_data = []
        for country, grp in combined_indeed.groupby("country"):
            r = grp["job_index"].corr(grp["ai_share_pct"])
            corr_data.append({"country":country,"r":round(r,3)})
        corr_df = pd.DataFrame(corr_data).sort_values("r")
        corr_df["color"] = corr_df["r"].apply(lambda x: NEG_COLOR if x<0 else POS_COLOR)

        fig = go.Figure(go.Bar(
            x=corr_df["r"], y=corr_df["country"], orientation="h",
            marker_color=corr_df["color"],
            text=corr_df["r"].apply(lambda x: f"r = {x:+.2f}"), textposition="outside"
        ))
        fig.add_shape(type="line", x0=0, x1=0, y0=-0.5, y1=len(corr_df)-0.5,
                      line=dict(color="#343A40", width=1.5))
        fig.update_layout(
            template="plotly_white", paper_bgcolor=CHART_BG, plot_bgcolor=CHART_PLOT,
            xaxis_title="Pearson r between total job postings and AI hiring share",
            height=360, margin=dict(t=20,r=80,l=130)
        )
        st.plotly_chart(fig, use_container_width=True)

        st.markdown("""
        <div class="story-box">
        <p><strong>Red bars (France, Italy, UK, Ireland, Canada):</strong> When total job postings
        grew, AI hiring share shrank as a percentage. General hiring grew faster than AI-specific
        roles, diluting the AI share. France (-0.73) is the strongest example.</p>
        <p><strong>Green bars (US, Germany, Australia):</strong> AI requirements grew as a share
        of postings even as total hiring contracted. These markets show genuine structural AI
        adoption independent of overall hiring volume.</p>
        </div>
        """, unsafe_allow_html=True)

    with tab3:
        st.markdown("### Did ChatGPT change things? For most countries, yes.")
        st.markdown("""
        <div class="story-box">
        <p>Each bubble is one country. The horizontal axis shows how much total job postings changed
        after ChatGPT launched compared to before. The vertical axis shows how much AI hiring share
        changed over the same period. Countries in the top-left corner saw AI hiring share increase
        even as total job postings contracted: the clearest sign of structural change.</p>
        </div>
        """, unsafe_allow_html=True)

        CHATGPT = pd.Timestamp("2022-11-30")
        pre  = combined_indeed[combined_indeed["month_dt"] <  CHATGPT]
        post = combined_indeed[combined_indeed["month_dt"] >= CHATGPT]
        summary = pd.DataFrame({
            "ai_pre":   pre.groupby("country")["ai_share_pct"].mean(),
            "ai_post":  post.groupby("country")["ai_share_pct"].mean(),
            "job_pre":  pre.groupby("country")["job_index"].mean(),
            "job_post": post.groupby("country")["job_index"].mean(),
        }).reset_index()
        summary["ai_change"]  = summary["ai_post"]  - summary["ai_pre"]
        summary["job_change"] = summary["job_post"] - summary["job_pre"]

        fig = go.Figure()
        for _, row in summary.iterrows():
            fig.add_trace(go.Scatter(
                x=[row["job_change"]], y=[row["ai_change"]], mode="markers+text",
                marker=dict(size=20, color=COUNTRY_COLORS.get(row["country"], NEUT_COLOR),
                            line=dict(width=1.5, color="white")),
                text=[row["country"]], textposition="top center",
                textfont=dict(size=11, color="#343A40"), showlegend=False
            ))
        fig.add_shape(type="line", x0=summary["job_change"].min()-2,
                      x1=summary["job_change"].max()+2, y0=0, y1=0,
                      line=dict(dash="dot", color=NEUT_COLOR, width=1))
        fig.add_shape(type="line", x0=0, x1=0,
                      y0=summary["ai_change"].min()-0.1, y1=summary["ai_change"].max()+0.1,
                      line=dict(dash="dot", color=NEUT_COLOR, width=1))
        fig.add_annotation(x=summary["job_change"].min(), y=summary["ai_change"].max()*0.9,
            text="AI up, jobs down (structural adoption)", showarrow=False,
            font=dict(size=10, color=INDEED_BLUE), bgcolor="rgba(255,255,255,0.8)")
        fig.add_annotation(x=summary["job_change"].max()*0.6, y=summary["ai_change"].min()*0.9,
            text="AI down, jobs up (denominator effect)", showarrow=False,
            font=dict(size=10, color=NEG_COLOR), bgcolor="rgba(255,255,255,0.8)")
        fig.update_layout(
            template="plotly_white", paper_bgcolor=CHART_BG, plot_bgcolor=CHART_PLOT,
            xaxis_title="Change in Total Job Posting Index (post minus pre ChatGPT)",
            yaxis_title="Change in AI Hiring Share % (post minus pre ChatGPT)",
            height=500, margin=dict(t=20,b=60)
        )
        st.plotly_chart(fig, use_container_width=True)


# ══════════════════════════════════════════════════════════════════════════════
# CORRELATION ANALYSIS
# ══════════════════════════════════════════════════════════════════════════════
elif page == "Correlation Analysis":
    st.markdown('<div class="neutral-page-header"><h1>Reddit Meets Indeed: Do They Track Each Other?</h1><p>53 weekly observations across 2025 · Pearson correlation with lag sweep from -8 to +8 weeks</p></div>', unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs(["3 Key Findings", "Explore Any Lag", "Fear vs Opportunity"])

    with tab1:
        st.markdown("""
        <div class="story-box">
        <p>Each dot in the charts below is one week in 2025. The horizontal axis is US AI hiring
        share on Indeed. The vertical axis is average Reddit sentiment that week (or a time-shifted
        version). A downward-sloping trend line means more AI hiring coincides with lower Reddit
        sentiment. An upward slope means the opposite.</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("#### Finding 1: All of Reddit vs AI Hiring, same week")
        col1, col2 = st.columns([3,1])
        with col1:
            fig, r = scatter_trend(base_m, "ai_share_pct", "daily_sentiment_score",
                REDDIT_ORANGE,
                "US AI Hiring Share (%)   [higher = more job postings require AI skills]",
                "Reddit Post Sentiment Score   [higher = more positive tone]")
            st.plotly_chart(fig, use_container_width=True)
        with col2:
            st.metric("Correlation (r)", f"{base_m['daily_sentiment_score'].corr(base_m['ai_share_pct']):.3f}")
            st.metric("Lag", "None")
            st.metric("Weeks of data", len(base_m))
            st.markdown("""<div class="story-box"><p style="font-size:0.85rem;">
            A weak but consistent negative slope. As AI hiring rose throughout 2025, aggregate
            Reddit post sentiment drifted quietly downward week by week.</p></div>""",
            unsafe_allow_html=True)

        st.divider()
        st.markdown("#### Finding 2: Tech Communities, measured 5 weeks after the hiring signal")
        col1, col2 = st.columns([3,1])
        with col1:
            fig, r = scatter_trend(tech_m, "ai_share_pct", "daily_sentiment_score",
                NEG_COLOR,
                "US AI Hiring Share (%)   [from 5 weeks before this sentiment reading]",
                "Tech Subreddit Sentiment   [r/artificial, r/ML, r/datascience, r/technology]")
            st.plotly_chart(fig, use_container_width=True)
        with col2:
            st.metric("Correlation (r)", f"{tech_m['daily_sentiment_score'].corr(tech_m['ai_share_pct']):.3f}")
            st.metric("Lag", "5 weeks")
            st.metric("Weeks of data", len(tech_m))
            st.markdown("""<div class="story-box"><p style="font-size:0.85rem;">
            Practitioners do not react immediately. The hiring signal takes about 5 weeks to
            percolate through news, job boards, and peer discussion before showing up as a
            mood drop in tech communities.</p></div>""", unsafe_allow_html=True)

        st.divider()
        st.markdown("#### Finding 3: r/Economics, measured 6 weeks after the hiring signal")
        col1, col2 = st.columns([3,1])
        with col1:
            fig, r = scatter_trend(econ_m, "ai_share_pct", "daily_sentiment_score",
                POS_COLOR,
                "US AI Hiring Share (%)   [from 6 weeks before this sentiment reading]",
                "r/Economics Sentiment Score   [higher = more optimistic tone]")
            st.plotly_chart(fig, use_container_width=True)
        with col2:
            st.metric("Correlation (r)", f"{econ_m['daily_sentiment_score'].corr(econ_m['ai_share_pct']):.3f}", delta="Positive")
            st.metric("Lag", "6 weeks")
            st.metric("Weeks of data", len(econ_m))
            st.markdown("""<div class="story-box"><p style="font-size:0.85rem;">
            The only positive correlation. Note that r/Economics posts have the most negative
            average score overall. But their <em>movement</em> tracks hiring positively: when
            hiring surges, their sentiment tends to rise 6 weeks later.</p></div>""",
            unsafe_allow_html=True)

    with tab2:
        st.markdown("### Explore the lag yourself")
        st.markdown(
            '<div class="story-box"><p>'
            'Use the controls to pick any community and shift the Indeed data forward or backward in time. '
            'A lag of -5 means: take AI hiring share from 5 weeks ago and compare it to Reddit sentiment this week. '
            'This tests whether the labor market predicts what Reddit communities will be feeling in the future.'
            '</p></div>', unsafe_allow_html=True)

        col_ctrl1, col_ctrl2 = st.columns([2,1])
        with col_ctrl1:
            sub_group = st.selectbox("Which community?", [
                "All subreddits",
                "Tech communities (r/artificial, r/ML, r/datascience, r/technology)",
                "r/Economics",
                "Career communities (r/jobs, r/cscareerquestions, r/careerguidance)",
                "r/Futurology"
            ])
            lag_val = st.slider("Time shift in weeks", -8, 8, 0,
                help="Set to -6 for r/Economics or -5 for tech communities to reproduce the paper findings.")
        with col_ctrl2:
            src_type = st.radio("Content type", ["Posts","Comments","Combined"], horizontal=False)
            st.markdown(
                '<div class="story-box"><p style="font-size:0.82rem;color:#6C757D;">'
                '<strong>Lag = -6:</strong> r/Economics finding: hiring 6 weeks ago predicts today sentiment (r = +0.416)<br><br>'
                '<strong>Lag = -5:</strong> Tech fear finding: hiring 5 weeks ago predicts sentiment (r = -0.304)<br><br>'
                '<strong>Lag = 0:</strong> Baseline: do both series move together this week? (r = -0.311)'
                '</p></div>', unsafe_allow_html=True)

        sub_map = {
            "All subreddits": ALL_SUBS,
            "Tech communities (r/artificial, r/ML, r/datascience, r/technology)": TECH_SUBS,
            "r/Economics": ["Economics"],
            "Career communities (r/jobs, r/cscareerquestions, r/careerguidance)": CAREER_SUBS,
            "r/Futurology": ["Futurology"]
        }
        sub_filter = sub_map[sub_group]
        type_map = {"Posts": "posts", "Comments": "comments", "Combined": "combined"}
        df_exp = reddit_daily[
            (reddit_daily["subreddit"].isin(sub_filter)) &
            (reddit_daily["type"] == type_map[src_type])
        ].copy()
        df_exp["week"] = df_exp["date"].dt.to_period("W")
        wk = df_exp.groupby("week")["daily_sentiment_score"].mean().reset_index()

        us_exp = indeed_daily[indeed_daily["country"]=="United States"].copy()
        us_exp["week"] = us_exp["date"].dt.to_period("W")
        us_exp_wk = us_exp.groupby("week")["ai_share_pct"].mean().reset_index()
        us_exp_wk["date"] = us_exp_wk["week"].dt.to_timestamp()
        wk["date"] = wk["week"].dt.to_timestamp()

        # Merge on date then apply shift — same method as 3 Key Findings tab
        merged_exp = wk.merge(us_exp_wk[["date","ai_share_pct"]], on="date", how="inner")
        if lag_val != 0:
            merged_exp["ai_share_pct"] = merged_exp["ai_share_pct"].shift(-lag_val)
            merged_exp = merged_exp.dropna()
        merged_exp = merged_exp.rename(columns={"ai_share_pct":"ai_share"})
        if len(merged_exp) > 3:
            r_exp = merged_exp["daily_sentiment_score"].corr(merged_exp["ai_share"])
            c1, c2, c3 = st.columns(3)
            c1.metric("Correlation (r)", f"{r_exp:.3f}")
            c2.metric("Direction", "Positive" if r_exp > 0 else "Negative")
            c3.metric("Data points", len(merged_exp))
            xlabel = (f"US AI Hiring Share (%)  [from {abs(lag_val)} weeks earlier  — hiring leads sentiment]"
                      if lag_val < 0 else (f"US AI Hiring Share (%)  [from {abs(lag_val)} weeks later  — sentiment leads hiring]"
                      if lag_val > 0 else "US AI Hiring Share (%)  [same week as sentiment]"))
            ylabel = f"Reddit Sentiment  ({sub_group.split('(')[0].strip()})"
            dot_color = POS_COLOR if r_exp > 0 else NEG_COLOR
            fig, _ = scatter_trend(merged_exp, "ai_share", "daily_sentiment_score",
                                   dot_color, xlabel, ylabel, height=420)
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.warning("Not enough overlapping data for this selection.")


    with tab3:
        st.markdown("### The same hiring data. Two completely opposite community reactions.")
        st.markdown("""
        <div class="story-box">
        <p>Each bar below shows the Pearson correlation at a specific lag from -8 to +8 weeks.
        Red bars mean the community becomes more negative when AI hiring is high. Green bars mean
        more positive. The peak bar for each community is annotated.</p>
        <p>Tech communities (left) peak negative around lag -5. r/Economics (right) peaks positive
        around lag -6. The hiring data leads sentiment in both cases, meaning the labor market
        moves first and Reddit discourse follows roughly 5 to 6 weeks later.</p>
        </div>
        """, unsafe_allow_html=True)

        fig = make_subplots(rows=1, cols=2,
            subplot_titles=["Tech Communities: Fear Signal",
                            "r/Economics: Opportunity Signal"])
        fig.add_trace(go.Bar(
            x=tech_lags["lag"], y=tech_lags["r"],
            marker_color=[NEG_COLOR if v<0 else POS_COLOR for v in tech_lags["r"]],
            name="Tech", text=tech_lags["r"].apply(lambda x: f"{x:.2f}"),
            textposition="outside", textfont=dict(size=9)
        ), row=1, col=1)
        fig.add_trace(go.Bar(
            x=econ_lags["lag"], y=econ_lags["r"],
            marker_color=[POS_COLOR if v>0 else NEG_COLOR for v in econ_lags["r"]],
            name="Econ", text=econ_lags["r"].apply(lambda x: f"{x:.2f}"),
            textposition="outside", textfont=dict(size=9)
        ), row=1, col=2)

        tech_peak = tech_lags.loc[tech_lags["r"].abs().idxmax()]
        econ_peak = econ_lags.loc[econ_lags["r"].abs().idxmax()]
        fig.add_annotation(x=tech_peak["lag"], y=tech_peak["r"]-0.04,
            text=f"Peak r={tech_peak['r']:.3f} at lag {int(tech_peak['lag'])}w",
            showarrow=True, arrowhead=2, row=1, col=1, font=dict(color=NEG_COLOR, size=11))
        fig.add_annotation(x=econ_peak["lag"], y=econ_peak["r"]+0.04,
            text=f"Peak r={econ_peak['r']:.3f} at lag {int(econ_peak['lag'])}w",
            showarrow=True, arrowhead=2, row=1, col=2, font=dict(color=POS_COLOR, size=11))
        for col in [1,2]:
            fig.add_shape(type="line", x0=-8.5, x1=8.5, y0=0, y1=0,
                          row=1, col=col, line=dict(color="#343A40", width=1.5))
        fig.update_layout(
            template="plotly_white", paper_bgcolor=CHART_BG, plot_bgcolor=CHART_PLOT,
            height=450, showlegend=False,
            xaxis_title="Lag in weeks  (negative = hiring data comes first)",
            xaxis2_title="Lag in weeks  (negative = hiring data comes first)",
            yaxis_title="Pearson r", yaxis2_title="Pearson r",
            margin=dict(t=50, b=60)
        )
        st.plotly_chart(fig, use_container_width=True)

        st.markdown("""
        <div class="contrast-box">
        <p><strong>How to read this:</strong> A bar at lag -5 for tech communities means: AI hiring
        share from 5 weeks ago correlates with tech community sentiment today. The negative value
        means higher past hiring predicts lower current sentiment. For r/Economics, the positive
        value means higher past hiring predicts higher current optimism. Same data, opposite directions.</p>
        </div>
        """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# METHODOLOGY
# ══════════════════════════════════════════════════════════════════════════════
elif page == "Methodology":
    st.markdown('<div class="neutral-page-header"><h1>How We Did This</h1><p>A plain-language walkthrough of every analytical decision.</p></div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="story-box">
        <span class="tag tag-r">Reddit Data</span>
        <h4 style="margin-top:10px">Arctic Shift API</h4>
        <p>We queried Reddit's full 2025 archive using eight search phrases related to AI and jobs.
        For each of nine subreddits, we collected up to 100 posts per month. For comments, we took
        the 30 most-discussed posts each month, fetched their top 60 comments, and kept 20: the 10
        most upvoted and the 10 longest. This gave us 9,215 posts and 38,126 comments. No API key required.</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="story-box">
        <span class="tag tag-r">Sentiment Scoring</span>
        <h4 style="margin-top:10px">VADER</h4>
        <p>VADER assigns each post and comment a score from -1 to +1. It handles slang,
        capitalization, and informal punctuation, making it well-suited for Reddit text. We scored
        posts and comments separately because they represent structurally different things: posts are
        deliberate agenda-setting statements, comments are reactive responses. The daily average
        sentiment per subreddit was then aggregated to weekly for the correlation analysis.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="story-box">
        <span class="tag tag-b">Indeed Data</span>
        <h4 style="margin-top:10px">Indeed Hiring Lab</h4>
        <p>Indeed publishes daily labor market data from its job posting platform. We used two
        datasets: AI hiring share (percentage of postings mentioning AI as a required skill, 9
        countries, 2019 to 2026) and a total job posting index (Feb 2020 = 100, same 9 countries).
        Together these let us separate genuine AI adoption from changes driven purely by overall
        hiring levels, which is the denominator effect.</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="story-box">
        <span class="tag tag-b">Lag Analysis</span>
        <h4 style="margin-top:10px">Finding the right time shift</h4>
        <p>We computed the Pearson correlation between weekly Reddit sentiment and weekly US AI
        hiring share at every lag from -8 to +8 weeks. The lag producing the strongest absolute
        correlation became the peak lag for that community. We tested seven different approaches
        before settling on weekly non-overlapping windows, giving 53 independent data points and
        the best balance of signal and statistical reliability.</p>
        </div>
        """, unsafe_allow_html=True)

    st.divider()
    st.markdown("### About the r/Economics finding")
    st.markdown("""
    <div class="story-box">
    <p>r/Economics has the most negative average post sentiment of any subreddit in the dataset (-0.04),
    yet it shows the strongest positive correlation with Indeed AI hiring data (r = +0.416 at lag 6 weeks).
    These two facts are not contradictory. They measure different things.</p>
    <p>The average score measures the overall tone of the community: r/Economics tends to post
    cautiously and analytically about AI's labor market implications. The correlation measures how
    that tone <em>moves over time</em> in relation to hiring data: when AI hiring surges on Indeed,
    r/Economics sentiment tends to rise about six weeks later, even from a low baseline. Economists
    frame hiring growth as productivity investment. Their mood does not start high, but it responds
    positively to the same signal that makes tech practitioners more anxious.</p>
    </div>
    """, unsafe_allow_html=True)

    st.divider()
    st.markdown("### What we cannot claim")
    for title, text in [
        ("Correlation is not causation",
         "An r of -0.311 is weak. Both series may be responding to a third factor such as tech news cycles rather than one causing the other."),
        ("Reddit is not the general public",
         "Reddit users skew younger, more technically literate, and more male than the general workforce. These findings reflect a specific vocal slice of online discourse."),
        ("2025 only",
         "We have no Reddit data from prior years, so we cannot say whether sentiment was better or worse before 2025."),
        ("Keyword sampling limits coverage",
         "We only captured posts containing exact phrases like 'ai jobs' or 'job market'. Posts discussing the same topics in different language were missed."),
        ("VADER is general-purpose",
         "VADER was not trained on labor market or AI-specific text. Domain-specific language and sarcasm may be scored incorrectly."),
        ("Indeed covers one platform",
         "Indeed is large but not exhaustive. Sectors that recruit through specialist boards or direct applications may be underrepresented."),
    ]:
        with st.expander(title):
            st.write(text)
