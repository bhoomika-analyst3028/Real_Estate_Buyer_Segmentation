import os
import html
import numpy as np
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

# ============================================================
# ESTATE INTELLIGENCE | Buyer Segmentation & Investment Profiling
# ============================================================
st.set_page_config(
    page_title="Estate Intelligence | Buyer Analytics",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------- THEME ----------------------------
BG = "#0A1020"
PANEL = "#111C31"
PANEL_ALT = "#172640"
BORDER = "#293B58"
GOLD = "#D8B978"
GOLD_LIGHT = "#F0D9A5"
TEXT = "#F4F0E8"
MUTED = "#A9B6C9"
BLUE = "#79A9D8"
TEAL = "#65B7A6"
PURPLE = "#A99AD8"
PINK = "#D995B2"
PALETTE = [GOLD, BLUE, TEAL, PURPLE, PINK, "#D98F65", "#9BBE83"]

st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap');
    :root {{
        --bg:{BG}; --panel:{PANEL}; --panel-alt:{PANEL_ALT};
        --border:{BORDER}; --gold:{GOLD}; --text:{TEXT}; --muted:{MUTED};
    }}
    html, body, [class*="css"] {{ font-family:'DM Sans',sans-serif; }}
    .stApp {{ background:radial-gradient(circle at 80% 0%, #1A2B47 0%, {BG} 42%); color:var(--text); }}
    [data-testid="stHeader"] {{ background:rgba(10,16,32,.92); }}
    .block-container {{ max-width:1600px; padding-top:1.25rem; padding-bottom:1.4rem; padding-left:2rem; padding-right:2rem; }}
    h1,h2,h3,h4 {{ color:var(--text)!important; }}
    p, label, [data-testid="stMarkdownContainer"] {{ color:#D8DFEA; }}
    [data-testid="stSidebar"] {{ background:#0D1729; border-right:1px solid var(--border); }}
    [data-testid="stSidebar"] > div:first-child {{ padding-top:1rem; }}
    [data-testid="stSidebar"] [data-testid="stVerticalBlock"] {{ gap:.65rem; }}
    [data-testid="stSidebar"] hr {{ border-color:var(--border); margin:.55rem 0; }}
    .side-brand {{ padding:15px 14px; border-radius:15px; border:1px solid #66583D; background:linear-gradient(145deg,#3C3528 0%,#17243A 58%,#111C30 100%); margin-bottom:8px; }}
    .side-brand-icon {{ font-size:23px; margin-bottom:7px; }}
    .side-brand-title {{ color:#F4DDAA; font-family:'Playfair Display',serif; font-size:19px; font-weight:700; line-height:1.2; }}
    .side-brand-sub {{ color:#B9C5D5; font-size:10px; line-height:1.5; margin-top:6px; }}
    .side-section {{ color:#E5D3AA; font-size:10px; font-weight:700; letter-spacing:1.5px; margin:8px 0 2px; }}
    .side-info-label {{ color:#9EADC1; font-size:9px; letter-spacing:1.1px; font-weight:700; line-height:1.4; overflow-wrap:anywhere; }}
    .side-info-value {{ color:#F1D9A5; font-size:18px; font-weight:700; line-height:1.2; margin-top:3px; overflow-wrap:anywhere; }}
    .side-info-note {{ display:block; max-width:100%; color:#AAB8CA; font-size:9px; line-height:1.35; margin-top:3px; overflow-wrap:break-word; word-break:normal; }}
    [data-testid="stSidebar"] [data-testid="stMarkdown"] {{ min-width:0; }}
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] {{ overflow-wrap:anywhere; }}
    [data-testid="stSelectbox"] label {{ color:#D9C79E!important; font-weight:600; font-size:.83rem; }}
    [data-testid="stSelectbox"] div[data-baseweb="select"] > div {{ background:#17243A; border-color:#354967; color:#F4F0E8; }}
    .hero {{
        position:relative; overflow:hidden; padding:25px 28px 23px 28px; border-radius:19px;
        background:linear-gradient(112deg,rgba(25,42,67,.98),rgba(14,24,42,.97) 60%,rgba(58,48,38,.72));
        border:1px solid #43516A; box-shadow:0 14px 36px rgba(0,0,0,.18); margin-bottom:16px;
    }}
    .hero:after {{ content:""; position:absolute; width:250px; height:250px; right:-65px; top:-130px; border:1px solid rgba(216,185,120,.32); border-radius:50%; box-shadow:0 0 0 24px rgba(216,185,120,.035),0 0 0 50px rgba(216,185,120,.025); }}
    .eyebrow {{ color:{GOLD}; font-size:10px; letter-spacing:2.4px; font-weight:700; text-transform:uppercase; }}
    .hero-title {{ font-family:'Playfair Display',serif; color:#F7F0E2; font-size:clamp(26px,3vw,39px); line-height:1.12; margin:8px 0 8px 0; }}
    .hero-sub {{ color:#B8C4D5; font-size:13px; max-width:780px; line-height:1.6; }}
    .hero-tag {{ display:inline-block; margin-top:15px; border:1px solid rgba(216,185,120,.48); color:#E9D5A9; border-radius:30px; padding:5px 11px; font-size:10px; letter-spacing:1px; }}
    /* KPI cards: fixed, predictable sizing prevents Streamlit column overlap. */
    .metric-card {{
    box-sizing:border-box;
    width:100%;
    min-width:0;
    min-height:125px;
    height:125px;
    padding:12px 14px 11px;
    border-radius:13px;
    border:1px solid rgba(240,217,165,.42);
    background:linear-gradient(145deg,rgba(216,185,120,.20),rgba(25,39,61,.98) 58%,#111D31);
    box-shadow:0 8px 20px rgba(0,0,0,.22), inset 0 1px 0 rgba(255,255,255,.06);
    display:flex;
    flex-direction:column;
    justify-content:space-between;
    overflow:hidden;
}}
    .metric-card.gold {{ border-color:rgba(240,217,165,.58); background:linear-gradient(145deg,#59492D 0%,#202A3B 56%,#111D31 100%); }}
    .metric-card.blue {{ border-color:rgba(121,169,216,.52); background:linear-gradient(145deg,#254766 0%,#1B2B42 58%,#111D31 100%); }}
    .metric-card.teal {{ border-color:rgba(101,183,166,.52); background:linear-gradient(145deg,#205247 0%,#1B2B40 58%,#111D31 100%); }}
    .metric-card.purple {{ border-color:rgba(169,154,216,.54); background:linear-gradient(145deg,#40365F 0%,#202A42 58%,#111D31 100%); }}
    .metric-card.rose {{ border-color:rgba(217,149,178,.52); background:linear-gradient(145deg,#57354B 0%,#202A40 58%,#111D31 100%); }}
    .metric-card.copper {{ border-color:rgba(217,143,101,.55); background:linear-gradient(145deg,#5A3B2C 0%,#202A40 58%,#111D31 100%); }}
    .metric-top {{ display:flex; justify-content:space-between; align-items:center; gap:10px; min-height:25px; }}
    .metric-label {{ color:#E4D8BE; font-size:10px; font-weight:700; letter-spacing:1.05px; line-height:1.35; text-transform:uppercase; overflow-wrap:anywhere; }}
    .metric-icon {{ color:#F4D58F; font-size:20px; line-height:1; flex:0 0 auto; text-shadow:0 0 12px rgba(240,217,165,.28); }}
    .metric-value {{ color:#FFF1CF; font-size:clamp(18px,1.65vw,25px); font-weight:750; margin-top:8px; line-height:1.18; overflow-wrap:anywhere; word-break:break-word; min-height:2.35em; display:flex; align-items:center; }}
    .metric-note {{ color:#B8C4D5; font-size:10px; line-height:1.35; margin-top:5px; overflow-wrap:anywhere; }}
    @media(max-width:1100px) {{ .metric-card {{height:154px; min-height:154px; padding:13px;}} .metric-value {{font-size:19px;}} }}
    .section-heading {{ display:flex; align-items:center; gap:10px; margin:13px 0 5px; }}
    .section-heading span {{ width:4px; height:22px; border-radius:5px; background:{GOLD}; display:inline-block; }}
    .section-heading b {{ color:#F1E8D7; font-size:16px; font-weight:650; }}
    .section-note {{ color:#92A2B8; font-size:11px; margin:0 0 10px 14px; }}
    .insight-card {{ height:100%; padding:15px 16px; background:linear-gradient(145deg,#172640,#111C30); border:1px solid #31445F; border-radius:14px; }}
    .insight-kicker {{ color:{GOLD}; font-size:9px; font-weight:700; letter-spacing:1.3px; text-transform:uppercase; }}
    .insight-title {{ color:#F2E9D8; font-size:15px; font-weight:700; margin:7px 0 5px; }}
    .insight-body {{ color:#AAB8CA; font-size:11px; line-height:1.55; }}
    .stTabs [data-baseweb="tab-list"] {{ gap:7px; background:transparent; border-bottom:1px solid #2C3E58; }}
    .stTabs [data-baseweb="tab"] {{ background:#142139; border:1px solid #2A3C56; border-radius:9px 9px 0 0; padding:9px 15px; color:#B9C5D5; height:auto; }}
    .stTabs [aria-selected="true"] {{ background:#26334A!important; color:#F1D9A5!important; border-color:#8B744B!important; }}
    [data-testid="stDataFrame"] {{ border:1px solid #30425D; border-radius:10px; }}
    .stDownloadButton button {{ border:1px solid #8B744B; color:#F0D9A5; background:#1B2A42; border-radius:9px; }}
    .stAlert {{ background:#18263B; border:1px solid #3B506D; }}
    hr {{ border-color:#2B3B53; }}
    @media(max-width:900px) {{ .block-container {{padding-left:1rem;padding-right:1rem;}} .hero {{padding:20px;}} }}
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------- DATA ----------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ML_DIR = os.path.join(BASE_DIR, "Machine_Learning")
DATA_PATH = os.path.join(ML_DIR, "hierarchical_clustered_buyers.csv")

@st.cache_data(show_spinner="Loading buyer intelligence data...")
def load_buyer_data(path):
    return pd.read_csv(path)

if not os.path.exists(DATA_PATH):
    st.error("Buyer dataset not found.")
    st.markdown(
        "Please keep **hierarchical_clustered_buyers.csv** inside the project's **Machine_Learning** folder."
    )
    st.stop()

try:
    buyers = load_buyer_data(DATA_PATH)
except Exception as exc:
    st.error(f"Could not read the buyer dataset: {exc}")
    st.stop()

# These are the core fields produced by the project's buyer-level workflow.
CORE_COLUMNS = ["client_id", "Hierarchical_Cluster"]
missing_core = [c for c in CORE_COLUMNS if c not in buyers.columns]
if missing_core:
    st.error(f"Required columns missing from the dataset: {', '.join(missing_core)}")
    st.stop()

# Keep calculations numeric even if a CSV column was saved as text.
NUMERIC_COLUMNS = [
    "age", "satisfaction_score", "total_properties", "total_purchase_value",
    "average_sale_price", "average_property_area", "total_property_area",
    "apartment_count", "office_count", "Hierarchical_Cluster",
]
for column in NUMERIC_COLUMNS:
    if column in buyers.columns:
        buyers[column] = pd.to_numeric(buyers[column], errors="coerce")
buyers = buyers.dropna(subset=["client_id", "Hierarchical_Cluster"]).copy()
buyers["Hierarchical_Cluster"] = buyers["Hierarchical_Cluster"].astype(int)

# ---------------------------- HELPERS ----------------------------
def has_col(column):
    return column in buyers.columns


def dropdown_values(data, column):
    if column not in data.columns:
        return ["All"]
    values = data[column].dropna().astype(str).unique().tolist()
    return ["All"] + sorted(values, key=str.lower)


def number_mean(data, column):
    if column not in data.columns:
        return np.nan
    return pd.to_numeric(data[column], errors="coerce").mean()


def fmt_number(value, digits=1):
    return "N/A" if pd.isna(value) else f"{value:,.{digits}f}"


def fmt_money(value, digits=0):
    return "N/A" if pd.isna(value) else f"${value:,.{digits}f}"


def metric_card(label, value, note, icon, accent="gold"):
    safe_accent = accent if accent in {"gold", "blue", "teal", "purple", "rose", "copper"} else "gold"
    st.markdown(
        f'''<div class="metric-card {safe_accent}">
            <div class="metric-top"><div class="metric-label">{html.escape(label)}</div><div class="metric-icon">{html.escape(str(icon))}</div></div>
            <div class="metric-value">{html.escape(str(value))}</div>
            <div class="metric-note">{html.escape(str(note))}</div>
        </div>''',
        unsafe_allow_html=True,
    )


def section_heading(title, note=None):
    st.markdown(
        f'<div class="section-heading"><span></span><b>{html.escape(title)}</b></div>',
        unsafe_allow_html=True,
    )
    if note:
        st.markdown(f'<div class="section-note">{html.escape(note)}</div>', unsafe_allow_html=True)


def insight_card(kicker, title, body):
    st.markdown(
        f'''<div class="insight-card"><div class="insight-kicker">{html.escape(kicker)}</div>
        <div class="insight-title">{html.escape(title)}</div><div class="insight-body">{html.escape(body)}</div></div>''',
        unsafe_allow_html=True,
    )


def style_chart(fig, height=350):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor=PANEL,
        plot_bgcolor=PANEL,
        font=dict(family="DM Sans, Arial", color=TEXT, size=11),
        title=dict(font=dict(size=15, color=GOLD_LIGHT), x=0.035, xanchor="left", y=0.97),
        height=height,
        margin=dict(l=22, r=22, t=65, b=42),
        legend=dict(font=dict(color="#C6D0DE", size=10), bgcolor="rgba(0,0,0,0)"),
        colorway=PALETTE,
        hoverlabel=dict(bgcolor="#0D1729", bordercolor=GOLD, font_color=TEXT),
    )
    # Remove chart gridlines consistently while retaining axis labels and ticks.
    fig.update_xaxes(showgrid=False, zeroline=False, showline=False, tickfont=dict(color="#B9C5D5"), title_font=dict(color="#D8C69E"))
    fig.update_yaxes(showgrid=False, zeroline=False, showline=False, tickfont=dict(color="#B9C5D5"), title_font=dict(color="#D8C69E"))
    return fig


def show_chart(fig, height=350):
    fig = style_chart(fig, height)
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False, "responsive": True})


def empty_chart_message(label):
    st.info(f"{label} is not available because the required column is not present in this dataset.")


def count_table(data, column, label):
    return data[column].fillna("Unknown").astype(str).value_counts().rename_axis(label).reset_index(name="Buyers")


def cluster_summary(data):
    aggregations = {"Total Buyers": ("client_id", "nunique")}
    possible = {
        "Average Age": ("age", "mean"),
        "Average Satisfaction": ("satisfaction_score", "mean"),
        "Average Properties": ("total_properties", "mean"),
        "Average Purchase Value": ("total_purchase_value", "mean"),
        "Average Sale Price": ("average_sale_price", "mean"),
        "Average Property Area": ("average_property_area", "mean"),
    }
    for output_name, (source, operation) in possible.items():
        if source in data.columns:
            aggregations[output_name] = (source, operation)
    result = data.groupby("Hierarchical_Cluster", as_index=False).agg(**aggregations)
    return result.round(2).sort_values("Hierarchical_Cluster")

# ---------------------------- SIDEBAR ----------------------------
st.sidebar.markdown(
    "<div class='side-brand'><div class='side-brand-icon'>⌂</div><div class='side-brand-title'>Estate Intelligence</div><div class='side-brand-sub'>REAL ESTATE BUYER ANALYTICS<br>Segmentation · Investment · Market Insights</div></div>",
    unsafe_allow_html=True,
)
st.sidebar.markdown("<div class='side-section'>PORTFOLIO FILTERS</div>", unsafe_allow_html=True)
st.sidebar.caption("Choose a segment to explore the buyer market.")
filter_columns = [
    ("Country", "country"),
    ("Region / State", "region"),
    ("Acquisition Purpose", "acquisition_purpose"),
    ("Client Type", "client_type"),
]
filter_choices = {}
for label, column in filter_columns:
    if has_col(column):
        filter_choices[column] = st.sidebar.selectbox(label, dropdown_values(buyers, column), index=0, key=f"filter_{column}")

filtered = buyers.copy()
for column, choice in filter_choices.items():
    if choice != "All":
        filtered = filtered[filtered[column].fillna("Unknown").astype(str) == choice]

if filtered.empty:
    st.warning("No buyers match the selected filters. Please change one of the sidebar filters.")
    st.stop()

# ---------------------------- HERO ----------------------------
st.markdown(
    '''<div class="hero">
        <div class="eyebrow">REAL ESTATE · DATA SCIENCE · MARKET INTELLIGENCE</div>
        <div class="hero-title">Machine Learning Based Buyer Segmentation and Investment Profiling for Real Estate Market Intelligence</div>
        <div class="hero-sub">A data-led view of real estate buyer profiles, purchasing behaviour and investment patterns — transforming customer-level data into actionable market intelligence.</div>
        <div class="hero-tag">MACHINE LEARNING ANALYTICS PLATFORM</div>
    </div>''',
    unsafe_allow_html=True,
)

# ---------------------------- KPI STRIP ----------------------------
total_buyers = filtered["client_id"].nunique()
avg_purchase = number_mean(filtered, "total_purchase_value")
avg_age = number_mean(filtered, "age")
avg_satisfaction = number_mean(filtered, "satisfaction_score")
avg_properties = number_mean(filtered, "total_properties")
investment_share = (filtered["acquisition_purpose"].astype(str).eq("Investment").mean() * 100) if has_col("acquisition_purpose") else np.nan
loan_share = (filtered["loan_applied"].astype(str).eq("Yes").mean() * 100) if has_col("loan_applied") else np.nan

kpis = [
    ("TOTAL BUYERS", f"{total_buyers:,}", "Unique buyers in current view", "♙", "gold"),
    ("AVG. PURCHASE VALUE", fmt_money(avg_purchase), "Mean total purchase value", "◇", "blue"),
    ("AVG. BUYER AGE", f"{fmt_number(avg_age)} yrs", "Average customer age", "◷", "teal"),
    ("INVESTMENT BUYERS", f"{fmt_number(investment_share)}%", "Share with investment purpose", "⌂", "purple"),
    ("AVG. PROPERTIES", fmt_number(avg_properties, 2), "Properties per buyer", "▦", "rose"),
    ("LOAN APPLICANTS", f"{fmt_number(loan_share)}%", "Share who applied for a loan", "↗", "copper"),
]
# Render two explicit rows so every KPI has its own stable Streamlit column.
for row_start in (0, 3):
    metric_cols = st.columns(3, gap="large")
    for col, item in zip(metric_cols, kpis[row_start:row_start + 3]):
        with col:
            metric_card(*item)
    if row_start == 0:
        st.write("")

st.write("")
tabs = st.tabs(["✦ Overview", "◈ Buyer Behaviour", "⌖ Market Geography", "♙ Buyer Segments", "⌘ Model Lab"])

# ============================================================
# TAB 1 — OVERVIEW
# ============================================================
with tabs[0]:
    section_heading("Portfolio at a glance", "A high-level snapshot of the buyers represented by the active filters.")
    left, right = st.columns([1, 1], gap="large")
    with left:
        if has_col("acquisition_purpose"):
            purpose = count_table(filtered, "acquisition_purpose", "Purpose")
            fig = px.pie(purpose, names="Purpose", values="Buyers", hole=0.68, title="Buyer purpose mix", color_discrete_sequence=[GOLD, BLUE, TEAL, PURPLE, PINK])
            fig.update_traces(textposition="inside", textinfo="percent", marker=dict(line=dict(color=PANEL, width=3)), hole=0.68)
            fig.add_annotation(text=f"{total_buyers:,}<br><span style='font-size:10px'>BUYERS</span>", x=0.5, y=0.5, showarrow=False, font=dict(size=19, color=TEXT))
            show_chart(fig, 365)
        else:
            empty_chart_message("Buyer purpose mix")
    with right:
        clusters = count_table(filtered, "Hierarchical_Cluster", "Cluster")
        clusters["Cluster"] = clusters["Cluster"].astype(str)
        fig = px.bar(clusters, x="Cluster", y="Buyers", title="Buyer segment distribution", color="Cluster", color_discrete_sequence=PALETTE, text="Buyers")
        fig.update_traces(textposition="outside", cliponaxis=False, marker_line_width=0)
        fig.update_layout(showlegend=False, yaxis_title="Number of buyers", xaxis_title="Hierarchical cluster")
        show_chart(fig, 365)

    left, right = st.columns([1.15, .85], gap="large")
    with left:
        if has_col("age") and has_col("total_purchase_value"):
            scatter = filtered.dropna(subset=["age", "total_purchase_value"]).copy()
            if not scatter.empty:
                fig = px.scatter(scatter, x="age", y="total_purchase_value", color="Hierarchical_Cluster", size="total_properties" if has_col("total_properties") else None, hover_data=[c for c in ["client_type", "acquisition_purpose", "country"] if c in scatter.columns], title="Buyer age vs. purchase value", color_discrete_sequence=PALETTE, opacity=.78)
                fig.update_layout(xaxis_title="Buyer age", yaxis_title="Total purchase value ($)")
                show_chart(fig, 370)
            else:
                empty_chart_message("Buyer age vs. purchase value")
        else:
            empty_chart_message("Buyer age vs. purchase value")
    with right:
        if has_col("client_type"):
            client_mix = count_table(filtered, "client_type", "Client Type")
            fig = px.bar(client_mix, x="Buyers", y="Client Type", orientation="h", title="Buyer profile by client type", color="Client Type", color_discrete_sequence=[GOLD, BLUE, TEAL, PURPLE])
            fig.update_layout(showlegend=False, yaxis={"categoryorder": "total ascending"})
            show_chart(fig, 370)
        else:
            empty_chart_message("Buyer profile by client type")

    section_heading("Key observations")
    a, b, c = st.columns(3, gap="medium")
    with a:
        top_purpose = filtered["acquisition_purpose"].mode().iloc[0] if has_col("acquisition_purpose") and not filtered["acquisition_purpose"].dropna().empty else "Not available"
        insight_card("MOST COMMON PURPOSE", str(top_purpose), "The most frequently recorded acquisition purpose in the current filtered buyer group.")
    with b:
        top_region = filtered["region"].mode().iloc[0] if has_col("region") and not filtered["region"].dropna().empty else "Not available"
        insight_card("LEADING REGION", str(top_region), "The region with the highest frequency in the current filtered buyer group.")
    with c:
        cluster_count = filtered["Hierarchical_Cluster"].nunique()
        insight_card("SEGMENTS IN VIEW", str(cluster_count), "Number of hierarchical clusters represented after applying the selected filters.")

# ============================================================
# TAB 2 — BUYER BEHAVIOUR
# ============================================================
with tabs[1]:
    section_heading("Purchasing behaviour", "Understand who buys, what they spend and how they enter the market.")
    left, right = st.columns(2, gap="large")
    with left:
        if has_col("age"):
            fig = px.histogram(filtered.dropna(subset=["age"]), x="age", nbins=18, title="Buyer age distribution", color_discrete_sequence=[GOLD], opacity=.9)
            fig.update_layout(xaxis_title="Age (years)", yaxis_title="Buyers", bargap=.12, showlegend=False)
            show_chart(fig)
        else:
            empty_chart_message("Buyer age distribution")
    with right:
        if has_col("acquisition_purpose") and has_col("total_purchase_value"):
            fig = px.box(filtered, x="acquisition_purpose", y="total_purchase_value", color="acquisition_purpose", title="Purchase value by acquisition purpose", color_discrete_sequence=[GOLD, BLUE, TEAL, PURPLE], points="outliers")
            fig.update_layout(xaxis_title="Acquisition purpose", yaxis_title="Total purchase value ($)", showlegend=False)
            show_chart(fig)
        else:
            empty_chart_message("Purchase value by acquisition purpose")

    left, right = st.columns(2, gap="large")
    with left:
        if has_col("loan_applied"):
            loan = count_table(filtered, "loan_applied", "Loan Applied")
            fig = px.pie(loan, names="Loan Applied", values="Buyers", hole=.56, title="Loan application split", color_discrete_sequence=[TEAL, GOLD, PURPLE])
            fig.update_traces(marker=dict(line=dict(color=PANEL, width=3)), textinfo="percent+label")
            show_chart(fig)
        else:
            empty_chart_message("Loan application split")
    with right:
        if has_col("referral_channel"):
            referral = count_table(filtered, "referral_channel", "Referral Channel")
            fig = px.bar(referral, x="Referral Channel", y="Buyers", title="How buyers discovered the business", color="Buyers", color_continuous_scale=[[0, "#455A78"], [1, GOLD]], text="Buyers")
            fig.update_traces(textposition="outside", cliponaxis=False)
            fig.update_layout(coloraxis_showscale=False, xaxis_title="Referral channel")
            show_chart(fig)
        else:
            empty_chart_message("Referral channel")

    if has_col("satisfaction_score"):
        section_heading("Buyer satisfaction")
        sat = filtered.dropna(subset=["satisfaction_score"])
        fig = px.histogram(sat, x="satisfaction_score", nbins=5, title="Satisfaction score distribution", color_discrete_sequence=[PURPLE])
        fig.update_layout(xaxis_title="Satisfaction score", yaxis_title="Buyers", bargap=.18)
        show_chart(fig, 310)

    section_heading("Portfolio summary by client type")
    summary_metrics = [c for c in ["total_properties", "total_purchase_value", "average_sale_price", "average_property_area"] if c in filtered.columns]
    if has_col("client_type") and summary_metrics:
        agg_map = {c: "mean" for c in summary_metrics}
        portfolio = filtered.groupby("client_type", dropna=False).agg(Buyers=("client_id", "nunique"), **{c: (c, "mean") for c in summary_metrics}).reset_index().round(2)
        st.dataframe(portfolio, use_container_width=True, hide_index=True)
    else:
        st.caption("Portfolio summary requires client_type and at least one portfolio metric in the dataset.")

# ============================================================
# TAB 3 — GEOGRAPHY
# ============================================================
with tabs[2]:
    section_heading("Market geography", "Explore buyer concentration across countries and regions.")
    if has_col("country"):
        country_map = count_table(filtered, "country", "Country")
        country_map["Country"] = country_map["Country"].astype(str).str.strip()
        country_map = country_map[country_map["Country"].ne("") & country_map["Country"].ne("nan")]
        if not country_map.empty:
            section_heading("Global buyer footprint", "Bubble size represents the number of buyers recorded in each country.")
            fig_map = px.scatter_geo(
                country_map,
                locations="Country",
                locationmode="country names",
                size="Buyers",
                color="Buyers",
                hover_name="Country",
                hover_data={"Buyers": ":,"},
                size_max=42,
                projection="natural earth",
                color_continuous_scale=[[0, "#49617F"], [0.55, "#79A9D8"], [1, GOLD]],
                title="Buyer distribution by country"
            )
            fig_map.update_geos(
                showframe=False, showcoastlines=True, coastlinecolor="#60728B",
                showcountries=True, countrycolor="#52647D",
                showland=True, landcolor="#1A2A40",
                showocean=True, oceancolor="#0C1728",
                bgcolor=PANEL,
            )
            fig_map.update_layout(
                template="plotly_dark",
                title=dict(
    text="Buyer distribution by country",
    font=dict(color="#FFFFFF", size=18),
    x=0.02,
    xanchor="left"
),
                paper_bgcolor=PANEL,
                plot_bgcolor=PANEL,
                font=dict(family="DM Sans, Arial", color=TEXT, size=11),
                geo=dict(bgcolor=PANEL, showframe=False),
                coloraxis_colorbar=dict(
                    title=dict(text="Buyers", font=dict(color="#FFFFFF", size=18)),
                    tickfont=dict(color=TEXT, size=11),
                    bgcolor="rgba(17,28,49,0.92)",
                    bordercolor=BORDER,
                    borderwidth=1,
                    outlinecolor=BORDER,
                    outlinewidth=1,
                    thickness=16,
                    len=0.78,
                ),
                margin=dict(l=12, r=28, t=58, b=12),
                height=500,
            )
            fig_map.update_geos(
                bgcolor=PANEL,
                lakecolor="#0C1728",
                landcolor="#1A2A40",
                showocean=True,
                oceancolor="#0C1728",
            )
            st.plotly_chart(
                fig_map,
                use_container_width=True,
                config={"displayModeBar": False, "responsive": True},
            )
        else:
            empty_chart_message("Global buyer footprint")
    else:
        empty_chart_message("Global buyer footprint")

    left, right = st.columns(2, gap="large")
    with left:
        if has_col("country"):
            country_counts = count_table(filtered, "country", "Country").head(12).sort_values("Buyers")
            fig = px.bar(country_counts, x="Buyers", y="Country", orientation="h", title="Top countries by buyer count", color="Buyers", color_continuous_scale=[[0, "#405575"], [1, GOLD]])
            fig.update_layout(coloraxis_showscale=False, yaxis={"categoryorder": "total ascending"})
            show_chart(fig, 350)
        else:
            empty_chart_message("Country distribution")
    with right:
        if has_col("region"):
            region_counts = count_table(filtered, "region", "Region").head(12).sort_values("Buyers")
            fig = px.bar(region_counts, x="Buyers", y="Region", orientation="h", title="Top regions by buyer count", color="Buyers", color_continuous_scale=[[0, "#405575"], [1, TEAL]])
            fig.update_layout(coloraxis_showscale=False, yaxis={"categoryorder": "total ascending"})
            show_chart(fig, 350)
        else:
            empty_chart_message("Region distribution")

    if has_col("country"):
        section_heading("Country-level buyer and value summary")
        agg = {"Total Buyers": ("client_id", "nunique")}
        if has_col("total_purchase_value"):
            agg["Average Purchase Value"] = ("total_purchase_value", "mean")
        if has_col("average_sale_price"):
            agg["Average Sale Price"] = ("average_sale_price", "mean")
        geo = filtered.groupby("country", dropna=False).agg(**agg).reset_index().round(2).sort_values("Total Buyers", ascending=False)
        st.dataframe(geo, use_container_width=True, hide_index=True)

# ============================================================
# TAB 4 — SEGMENTS
# ============================================================
with tabs[3]:
    section_heading("Hierarchical buyer segments", "Compare the size and average profile of each machine-learning segment.")
    profile = cluster_summary(filtered)
    st.dataframe(profile, use_container_width=True, hide_index=True)

    left, right = st.columns([1, 1], gap="large")
    with left:
        if "Average Purchase Value" in profile.columns:
            fig = px.bar(profile, x="Hierarchical_Cluster", y="Average Purchase Value", color="Hierarchical_Cluster", title="Average purchase value by segment", text="Average Purchase Value", color_discrete_sequence=PALETTE)
            fig.update_traces(texttemplate="$%{y:,.0f}", textposition="outside", cliponaxis=False)
            fig.update_layout(showlegend=False, xaxis_title="Hierarchical cluster", yaxis_title="Average purchase value ($)")
            show_chart(fig, 370)
        else:
            empty_chart_message("Average purchase value by segment")
    with right:
        fig = px.pie(profile, names=profile["Hierarchical_Cluster"].astype(str), values="Total Buyers", hole=.58, title="Segment share of buyer base", color_discrete_sequence=PALETTE)
        fig.update_traces(textinfo="percent+label", marker=dict(line=dict(color=PANEL, width=3)))
        show_chart(fig, 370)

    if has_col("acquisition_purpose"):
        section_heading("Acquisition purpose within each segment")
        purpose_cluster = pd.crosstab(filtered["Hierarchical_Cluster"], filtered["acquisition_purpose"].fillna("Unknown")).reset_index()
        purpose_names = [c for c in purpose_cluster.columns if c != "Hierarchical_Cluster"]
        if purpose_names:
            fig = px.bar(purpose_cluster, x="Hierarchical_Cluster", y=purpose_names, barmode="stack", title="Purpose mix by hierarchical cluster", color_discrete_sequence=[GOLD, BLUE, TEAL, PURPLE, PINK])
            fig.update_layout(xaxis_title="Hierarchical cluster", yaxis_title="Number of buyers", legend_title="Acquisition purpose")
            show_chart(fig, 350)

    section_heading("Segment profile cards")
    cards = st.columns(min(4, max(1, len(profile))), gap="small")
    for idx, (_, row) in enumerate(profile.iterrows()):
        with cards[idx % len(cards)]:
            cluster_id = int(row["Hierarchical_Cluster"])
            buyers_n = int(row["Total Buyers"])
            age_text = f"{row['Average Age']:.1f} yrs" if "Average Age" in profile.columns and pd.notna(row["Average Age"]) else "N/A"
            purchase_text = fmt_money(row["Average Purchase Value"]) if "Average Purchase Value" in profile.columns else "N/A"
            properties_text = f"{row['Average Properties']:.2f}" if "Average Properties" in profile.columns and pd.notna(row["Average Properties"]) else "N/A"
            st.markdown(
                f'''<div class="insight-card"><div class="insight-kicker">BUYER SEGMENT</div>
                <div class="insight-title">Cluster {cluster_id}</div>
                <div class="insight-body"><b style="color:#F0D9A5">{buyers_n:,}</b> buyers<br>Average age: {age_text}<br>Average properties: {properties_text}<br>Average purchase: {purchase_text}</div></div>''',
                unsafe_allow_html=True,
            )

# ============================================================
# TAB 5 — MODEL LAB
# ============================================================
with tabs[4]:
    section_heading("Clustering model evaluation", "Compare the silhouette scores obtained during the project's model evaluation.")
    model_comparison = pd.DataFrame({
        "Model": ["K-Means", "Hierarchical"],
        "Silhouette Score": [0.0903, 0.2359],
    })
    left, right = st.columns([1.15, .85], gap="large")
    with left:
        fig = px.bar(model_comparison, x="Model", y="Silhouette Score", color="Model", text="Silhouette Score", title="Silhouette score comparison", color_discrete_sequence=[BLUE, GOLD])
        fig.update_traces(texttemplate="%{y:.4f}", textposition="outside", cliponaxis=False, marker_line_width=0)
        fig.update_layout(showlegend=False, yaxis_title="Silhouette score", yaxis_range=[0, .30])
        show_chart(fig, 390)
    with right:
        insight_card("HIGHER SCORE IN THIS RUN", "Hierarchical clustering", "The recorded silhouette score is higher for Hierarchical clustering (0.2359) than for K-Means (0.0903) in this project run.")
        st.write("")
        insight_card("INTERPRETATION", "Segments need careful reading", "Both scores indicate limited cluster separation. Treat the clusters as exploratory buyer profiles, not as definitive or predictive investment categories.")
    st.dataframe(model_comparison, use_container_width=True, hide_index=True)
    st.caption("Silhouette score measures how well-separated the clusters are. A higher score is better, but the values here still suggest modest separation.")

