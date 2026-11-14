import streamlit as st
import pandas as pd
import numpy as np
from pathlib import Path
import requests

# Try importing Plotly, fallback gracefully if unavailable
HAS_PLOTLY = False
try:
    import plotly.graph_objects as go
    import plotly.express as px
    HAS_PLOTLY = True
except ImportError:
    HAS_PLOTLY = False

# -------------------- Page Configuration --------------------
st.set_page_config(
    page_title="BFSS | Enterprise Risk Intelligence",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

DATA_PATH = Path(__file__).resolve().parent / "data" / "demo_transactions.csv"
API_URL = "http://127.0.0.1:8000"

@st.cache_data
def load_demo_data():
    if not DATA_PATH.exists():
        # Fallback dataset if file not found
        dates = pd.date_range(start="2026-01-01", periods=30, freq="D")
        return pd.DataFrame({
            "user_id": ["U001"] * 30,
            "date": dates,
            "type": ["CREDIT" if i % 10 == 0 else "DEBIT" for i in range(30)],
            "amount": [45000 if i % 10 == 0 else 1500 + (i*100)%3000 for i in range(30)],
            "category": ["Income" if i % 10 == 0 else "Shopping" for i in range(30)]
        })
    df = pd.read_csv(DATA_PATH)
    df["date"] = pd.to_datetime(df["date"])
    return df

df = load_demo_data()

# -------------------- Enterprise Design System (CSS) --------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

:root {
    --bg-main: #0B0F19;
    --bg-card: #151C2C;
    --bg-card-hover: #1E293B;
    --border-card: rgba(255, 255, 255, 0.08);
    --border-subtle: rgba(255, 255, 255, 0.05);
    --text-primary: #F8FAFC;
    --text-secondary: #94A3B8;
    --text-muted: #64748B;
    --accent-blue: #3B82F6;
    --accent-indigo: #6366F1;
    --accent-cyan: #06B6D4;
    --status-stable: #10B981;
    --status-stable-bg: rgba(16, 185, 129, 0.12);
    --status-moderate: #F59E0B;
    --status-moderate-bg: rgba(245, 158, 11, 0.12);
    --status-risk: #EF4444;
    --status-risk-bg: rgba(239, 68, 68, 0.12);
}

html, body, [class*="css"] {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
}

.stApp {
    background-color: var(--bg-main);
    color: var(--text-primary);
}

.block-container {
    padding: 1.5rem 2.5rem 3rem 2.5rem !important;
    max-width: 1560px;
}

/* Sidebar Custom Styling */
section[data-testid="stSidebar"] {
    background-color: #070A12 !important;
    border-right: 1px solid var(--border-card);
}

section[data-testid="stSidebar"] * {
    color: var(--text-primary) !important;
}

section[data-testid="stSidebar"] .stSelectbox label {
    color: var(--text-secondary) !important;
    font-size: 0.8rem !important;
    text-transform: uppercase;
    letter-spacing: 0.05em;
}

/* Custom Header Banner */
.executive-header {
    background: linear-gradient(135deg, #111827 0%, #1E1B4B 50%, #0F172A 100%);
    border: 1px solid rgba(99, 102, 241, 0.25);
    border-radius: 16px;
    padding: 24px 30px;
    margin-bottom: 24px;
    position: relative;
    overflow: hidden;
    box-shadow: 0 10px 30px -10px rgba(0, 0, 0, 0.5);
}

.executive-header::before {
    content: '';
    position: absolute;
    top: -50%;
    right: -20%;
    width: 400px;
    height: 400px;
    background: radial-gradient(circle, rgba(99, 102, 241, 0.15) 0%, rgba(0, 0, 0, 0) 70%);
    pointer-events: none;
}

.executive-header h1 {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 26px;
    font-weight: 700;
    letter-spacing: -0.02em;
    color: #FFFFFF;
    margin: 0 0 6px 0;
    display: flex;
    align-items: center;
    gap: 12px;
}

.executive-header p {
    color: #94A3B8;
    font-size: 14px;
    margin: 0;
}

/* Metric Cards */
.kpi-card {
    background: var(--bg-card);
    border: 1px solid var(--border-card);
    border-radius: 14px;
    padding: 20px;
    transition: transform 0.2s ease, border-color 0.2s ease;
    height: 100%;
}

.kpi-card:hover {
    border-color: rgba(99, 102, 241, 0.4);
    transform: translateY(-2px);
}

.kpi-label {
    font-size: 11px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--text-muted);
    margin-bottom: 8px;
    display: flex;
    align-items: center;
    justify-content: space-between;
}

.kpi-value {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 28px;
    font-weight: 800;
    color: var(--text-primary);
    letter-spacing: -0.02em;
    line-height: 1.1;
}

.kpi-subtext {
    font-size: 12px;
    color: var(--text-secondary);
    margin-top: 8px;
    display: flex;
    align-items: center;
    gap: 6px;
}

/* Badges */
.badge-stable {
    background: var(--status-stable-bg);
    color: var(--status-stable);
    border: 1px solid rgba(16, 185, 129, 0.3);
    padding: 4px 12px;
    border-radius: 9999px;
    font-size: 12px;
    font-weight: 600;
    display: inline-flex;
    align-items: center;
    gap: 6px;
}

.badge-moderate {
    background: var(--status-moderate-bg);
    color: var(--status-moderate);
    border: 1px solid rgba(245, 158, 11, 0.3);
    padding: 4px 12px;
    border-radius: 9999px;
    font-size: 12px;
    font-weight: 600;
    display: inline-flex;
    align-items: center;
    gap: 6px;
}

.badge-risk {
    background: var(--status-risk-bg);
    color: var(--status-risk);
    border: 1px solid rgba(239, 68, 68, 0.3);
    padding: 4px 12px;
    border-radius: 9999px;
    font-size: 12px;
    font-weight: 600;
    display: inline-flex;
    align-items: center;
    gap: 6px;
}

/* Section Title */
.section-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin: 28px 0 16px 0;
    padding-bottom: 8px;
    border-bottom: 1px solid var(--border-subtle);
}

.section-title {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 17px;
    font-weight: 700;
    color: var(--text-primary);
    letter-spacing: -0.01em;
}

/* Indicator Progress Bar Card */
.indicator-card {
    background: var(--bg-card);
    border: 1px solid var(--border-card);
    border-radius: 14px;
    padding: 18px 22px;
    margin-bottom: 14px;
}

.indicator-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 10px;
}

.indicator-name {
    font-size: 14px;
    font-weight: 600;
    color: var(--text-primary);
}

.indicator-val {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 16px;
    font-weight: 700;
    color: var(--accent-cyan);
}

.progress-bg {
    background: rgba(255, 255, 255, 0.08);
    border-radius: 999px;
    height: 8px;
    width: 100%;
    overflow: hidden;
}

.progress-fill {
    height: 100%;
    border-radius: 999px;
    background: linear-gradient(90deg, #3B82F6 0%, #06B6D4 100%);
    transition: width 0.6s ease;
}

/* Insight Callouts */
.insight-box {
    background: rgba(30, 41, 59, 0.5);
    border: 1px solid var(--border-card);
    border-left: 3px solid var(--accent-blue);
    border-radius: 10px;
    padding: 14px 16px;
    margin-bottom: 12px;
    font-size: 13px;
    color: var(--text-secondary);
    line-height: 1.5;
}

.insight-box strong {
    color: var(--text-primary);
}

/* Pipeline Flow SVG Container */
.pipeline-container {
    background: var(--bg-card);
    border: 1px solid var(--border-card);
    border-radius: 14px;
    padding: 24px;
    text-align: center;
}

/* Streamlit Widget Overrides */
div[data-baseweb="select"] > div {
    background-color: var(--bg-card) !important;
    border-color: var(--border-card) !important;
    color: var(--text-primary) !important;
    border-radius: 10px !important;
}

div[data-testid="stMarkdownContainer"] p {
    color: var(--text-secondary);
}

div[data-testid="stMetricValue"] {
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    color: var(--text-primary) !important;
}

.footer-bar {
    border-top: 1px solid var(--border-subtle);
    padding-top: 20px;
    margin-top: 40px;
    color: var(--text-muted);
    font-size: 12px;
    display: flex;
    justify-content: space-between;
    align-items: center;
}
</style>
""", unsafe_allow_html=True)

# -------------------- Sidebar Branding & Controls --------------------
with st.sidebar:
    st.markdown("""
    <div style="padding: 10px 0 20px 0;">
        <div style="display: flex; align-items: center; gap: 10px;">
            <div style="background: linear-gradient(135deg, #3B82F6, #6366F1); width: 36px; height: 36px; border-radius: 10px; display: flex; align-items: center; justify-content: center; font-weight: 800; font-size: 18px; color: white;">⚡</div>
            <div>
                <div style="font-family: 'Plus Jakarta Sans', sans-serif; font-weight: 800; font-size: 18px; letter-spacing: -0.02em; color: white;">BFSS Intelligence</div>
                <div style="font-size: 11px; color: #64748B; font-weight: 500;">Risk Analytics Platform</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<div style='font-size: 11px; text-transform: uppercase; letter-spacing: 0.08em; color: #64748B; font-weight: 600; margin-bottom: 8px;'>Navigation</div>", unsafe_allow_html=True)
    page = st.radio(
        "Navigation",
        [
            "Dashboard Overview",
            "New User Assessment",
            "Behavioural Analytics",
            "Explainable Score",
            "Score Simulator",
            "ML Benchmarks"
        ],
        label_visibility="collapsed"
    )

    st.markdown("<div style='height: 20px;'></div>", unsafe_allow_html=True)
    st.markdown("<div style='font-size: 11px; text-transform: uppercase; letter-spacing: 0.08em; color: #64748B; font-weight: 600; margin-bottom: 8px;'>Target Entity</div>", unsafe_allow_html=True)
    selected_user = st.selectbox("User ID", sorted(df["user_id"].unique()))

    st.markdown("<div style='height: 30px;'></div>", unsafe_allow_html=True)
    st.markdown("""
    <div style="background: rgba(30, 41, 59, 0.6); border: 1px solid rgba(255,255,255,0.06); border-radius: 12px; padding: 14px;">
        <div style="display: flex; align-items: center; gap: 8px; font-size: 12px; font-weight: 600; color: #10B981; margin-bottom: 4px;">
            <span style="width: 8px; height: 8px; background: #10B981; border-radius: 50%; display: inline-block;"></span> System Status
        </div>
        <div style="font-size: 11px; color: #94A3B8;">FastAPI Connected • BFSS Assessment Active</div>
    </div>
    """, unsafe_allow_html=True)


# -------------------- Backend-Based Feature Calculation --------------------

def get_backend_assessment(user_id):
    try:
        response = requests.get(
            f"{API_URL}/assessment/{user_id}",
            timeout=15
        )
        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException as error:
        st.error(f"Could not retrieve BFSS assessment: {error}")
        return None


user_df = df[df["user_id"] == selected_user].copy()

backend_result = get_backend_assessment(selected_user)

if backend_result is None:
    st.warning("No backend assessment available for this user.")
    st.stop()

bfss = float(backend_result["bfss"])
spend_cons = float(backend_result["spending_consistency"])
cash_stab = float(backend_result["income_stability"])
regularity = float(backend_result["transaction_regularity"])
financial_discipline = float(backend_result["financial_discipline"])

risk_label = str(backend_result["behaviour_label"])

credits = user_df.loc[
    user_df["type"] == "CREDIT", "amount"
].sum()

debits = user_df.loc[
    user_df["type"] == "DEBIT", "amount"
].sum()

user_df["month"] = user_df["date"].dt.to_period("M")

monthly_spend = (
    user_df[user_df["type"] == "DEBIT"]
    .groupby("month")["amount"].sum()
)

monthly_income = (
    user_df[user_df["type"] == "CREDIT"]
    .groupby("month")["amount"].sum()
)

net_cash = credits - debits

if risk_label == "Stable":
    risk_badge = '<span class="badge-stable">● Stable</span>'
    score_color = "#10B981"

elif risk_label == "Moderate":
    risk_badge = '<span class="badge-moderate">● Moderate</span>'
    score_color = "#F59E0B"

else:
    risk_badge = '<span class="badge-risk">● Unstable</span>'
    score_color = "#EF4444"


# -------------------- Gauge Helper Function --------------------
def create_score_gauge(score, title="BFSS Score"):
    if not HAS_PLOTLY:
        return None
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=score,
        domain={'x': [0, 1], 'y': [0, 1]},
        number={'suffix': "/100", 'font': {'size': 44, 'family': "Plus Jakarta Sans", 'color': "#FFFFFF"}},
        title={'text': title, 'font': {'size': 14, 'color': "#94A3B8"}},
        gauge={
            'axis': {'range': [0, 100], 'tickwidth': 1, 'tickcolor': "#475569"},
            'bar': {'color': score_color, 'thickness': 0.25},
            'bgcolor': "rgba(15, 23, 42, 0.6)",
            'bordercolor': "rgba(255, 255, 255, 0.1)",
            'steps': [
                {'range': [0, 65], 'color': 'rgba(239, 68, 68, 0.15)'},
                {'range': [65, 80], 'color': 'rgba(245, 158, 11, 0.15)'},
                {'range': [80, 100], 'color': 'rgba(16, 185, 129, 0.15)'}
            ],
            'threshold': {
                'line': {'color': "#FFFFFF", 'width': 3},
                'thickness': 0.75,
                'value': score
            }
        }
    ))
    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        margin=dict(l=20, r=20, t=40, b=20),
        height=240
    )
    return fig

# ==============================================================================
# PAGE 1: DASHBOARD OVERVIEW
# ==============================================================================
if page == "Dashboard Overview":
    # Executive Header
    st.markdown(f"""
    <div class="executive-header">
        <div style="display:flex; justify-content:space-between; align-items:flex-start;">
            <div>
                <h1>Behavioural Financial Stability Score Dashboard</h1>
                <p>Real-time creditworthiness & stability evaluation derived from UPI transaction patterns.</p>
            </div>
            <div>
                {risk_badge}
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Top KPI Cards Row
    k1, k2, k3, k4 = st.columns(4)
    with k1:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-label">BFSS Assessment <span>◈</span></div>
            <div class="kpi-value" style="color: {score_color};">{bfss}<span style="font-size:16px; font-weight:500; color:#64748B;">/100</span></div>
            <div class="kpi-subtext">Classified: <strong style="color:#F8FAFC;">{risk_label}</strong></div>
        </div>
        """, unsafe_allow_html=True)
    with k2:
        mean_inc = monthly_income.mean() if len(monthly_income) else 0
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-label">Avg Monthly Income <span>↑</span></div>
            <div class="kpi-value">₹{mean_inc:,.0f}</div>
            <div class="kpi-subtext"><span style="color:#10B981;">▲ Verified</span> via CREDIT signals</div>
        </div>
        """, unsafe_allow_html=True)
    with k3:
        mean_spd = monthly_spend.mean() if len(monthly_spend) else 0
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-label">Avg Monthly Spend <span>↓</span></div>
            <div class="kpi-value">₹{mean_spd:,.0f}</div>
            <div class="kpi-subtext"><span style="color:#3B82F6;">● {len(user_df[user_df['type']=='DEBIT'])}</span> DEBIT transactions</div>
        </div>
        """, unsafe_allow_html=True)
    with k4:
        net_color = "#10B981" if net_cash >= 0 else "#EF4444"
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-label">Net Cash Flow <span>⚖</span></div>
            <div class="kpi-value" style="color: {net_color};">₹{net_cash:,.0f}</div>
            <div class="kpi-subtext">Total inflow minus total outflow</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="section-header"><div class="section-title">Score Analysis & Sub-Indicators</div></div>', unsafe_allow_html=True)
    
    c_left, c_right = st.columns([1.2, 1.8])
    
    with c_left:
        st.markdown('<div class="kpi-card" style="text-align:center;">', unsafe_allow_html=True)
        if HAS_PLOTLY:
            fig_g = create_score_gauge(bfss, f"Target User: {selected_user}")
            st.plotly_chart(fig_g, use_container_width=True, config={'displayModeBar': False})
        else:
            st.markdown(f"<h1 style='font-size:64px; color:{score_color}; margin:20px 0;'>{bfss}</h1>", unsafe_allow_html=True)
        
        st.markdown(f"""
        <div style="font-size:13px; color:#94A3B8; margin-top: -10px;">
            Weighted Composite Score (25% each across four behavioural indicators)
        </div>
        """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with c_right:
        # Spending Consistency Card
        st.markdown(f"""
        <div class="indicator-card">
            <div class="indicator-header">
                <span class="indicator-name">Spending Consistency (Weight: 25%)</span>
                <span class="indicator-val">{spend_cons} / 100</span>
            </div>
            <div class="progress-bg">
                <div class="progress-fill" style="width: {spend_cons}%;"></div>
            </div>
            <div style="font-size:12px; color:#64748B; margin-top:8px;">
                Measures variance in month-to-month expenditure. Low variance signals disciplined budgeting.
            </div>
        </div>
        """, unsafe_allow_html=True)

        # Cash-flow Stability Card
        st.markdown(f"""
        <div class="indicator-card">
            <div class="indicator-header">
                <span class="indicator-name">Income Stability (Weight: 25%)</span>
                <span class="indicator-val">{cash_stab} / 100</span>
            </div>
            <div class="progress-bg">
                <div class="progress-fill" style="width: {cash_stab}%; background: linear-gradient(90deg, #6366F1, #8B5CF6);"></div>
            </div>
            <div style="font-size:12px; color:#64748B; margin-top:8px;">
                Measures predictability of incoming credit transactions across observed monthly cycles.
            </div>
        </div>
        """, unsafe_allow_html=True)

        # Transaction Regularity Card
        st.markdown(f"""
        <div class="indicator-card">
            <div class="indicator-header">
                <span class="indicator-name">Transaction Regularity (Weight: 25%)</span>
                <span class="indicator-val">{regularity} / 100</span>
            </div>
            <div class="progress-bg">
                <div class="progress-fill" style="width: {regularity}%; background: linear-gradient(90deg, #10B981, #06B6D4);"></div>
            </div>
            <div style="font-size:12px; color:#64748B; margin-top:8px;">
                Measures account activity frequency and transaction density over active windows.
            </div>
        </div>
        """, unsafe_allow_html=True)

        # Financial Discipline Card
        st.markdown(f"""
        <div class="indicator-card">
            <div class="indicator-header">
                <span class="indicator-name">Financial Discipline (Weight: 25%)</span>
                <span class="indicator-val">{financial_discipline:.2f} / 100</span>
            </div>
            <div class="progress-bg">
                <div class="progress-fill"
                     style="width: {financial_discipline}%; background: linear-gradient(90deg, #F59E0B, #10B981);">
                </div>
            </div>
            <div style="font-size:12px; color:#64748B; margin-top:8px;">
                Measures financial discipline using the backend behavioural scoring framework.
            </div>
        </div>
        """, unsafe_allow_html=True)

    # Observations and Pipeline Architecture Section
    
    st.markdown(
        '<div class="section-header"><div class="section-title">Behavioural Insights & Engine Pipeline</div></div>',
        unsafe_allow_html=True
    )

    col_a, col_b = st.columns(2)

    with col_a:
        st.markdown('<div class="kpi-card">', unsafe_allow_html=True)

        st.markdown(
            "<div style='font-size:15px; font-weight:700; color:white; margin-bottom:14px;'>Key Behavioural Diagnostics</div>",
            unsafe_allow_html=True
        )

        st.markdown(f"""
        <div class="insight-box">
            <strong>Spending Consistency (25%):</strong>
            {spend_cons:.2f}/100.
            {"Consistent spending pattern observed." if spend_cons >= 70 else "Spending fluctuations observed."}
        </div>

        <div class="insight-box">
            <strong>Income Stability (25%):</strong>
            {cash_stab:.2f}/100.
            {"Income patterns are relatively stable." if cash_stab >= 70 else "Income variations observed."}
        </div>

        <div class="insight-box">
            <strong>Transaction Regularity (25%):</strong>
            {regularity:.2f}/100.
            Transaction activity across the observed period.
        </div>

        <div class="insight-box">
            <strong>Financial Discipline (25%):</strong>
            {financial_discipline:.2f}/100.
            Behavioural financial discipline indicator.
        </div>
        """, unsafe_allow_html=True)

        st.markdown('</div>', unsafe_allow_html=True)

    with col_b:
        st.markdown('<div class="pipeline-container">', unsafe_allow_html=True)

        st.markdown(
            "<div style='font-size:15px; font-weight:700; color:white; margin-bottom:14px;'>BFSS Scoring Pipeline Architecture</div>",
            unsafe_allow_html=True
        )

        pipeline_steps = [
            ("UPI Data", "Raw Transactions", "#3B82F6"),
            ("ETL Cleaning", "Data Processing", "#475569"),
            ("Feature Engineering", "Behavioural Indicators", "#6366F1"),
            ("BFSS Engine", "Four Equal Weights", "#3B82F6"),
            ("Decision Tree", "ML Classification", "#06B6D4")
        ]

        pipeline_cols = st.columns([1, 0.15, 1, 0.15, 1, 0.15, 1, 0.15, 1])

        positions = [0, 2, 4, 6, 8]

        for i, pos in enumerate(positions):
            title, subtitle, border = pipeline_steps[i]

            with pipeline_cols[pos]:
                st.markdown(f"""
                <div style="background:#1E293B;
                            border:1px solid {border};
                            border-radius:8px;
                            padding:12px 5px;
                            text-align:center;
                            min-height:75px;
                            display:flex;
                            flex-direction:column;
                            justify-content:center;">
                    <div style="color:#F8FAFC;font-size:11px;font-weight:700;">
                        {title}
                    </div>
                    <div style="color:#94A3B8;font-size:9px;margin-top:5px;">
                        {subtitle}
                    </div>
                </div>
                """, unsafe_allow_html=True)

            if i < len(positions) - 1:
                with pipeline_cols[pos + 1]:
                    st.markdown(
                        "<div style='text-align:center;color:#64748B;font-size:18px;padding-top:25px;'>→</div>",
                        unsafe_allow_html=True
                    )

        st.markdown('</div>', unsafe_allow_html=True)


# ==============================================================================
# NEW PAGE: NEW USER ASSESSMENT
# ==============================================================================
elif page == "New User Assessment":

    st.markdown("""
    <div class="executive-header">
        <h1>New User Behavioural Assessment</h1>
        <p>Enter UPI transaction details to generate a BFSS and ML assessment.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### User Information")
    user_id = st.text_input("Enter New User ID", placeholder="Example: U028")

    st.markdown("### Transaction Details")
    st.caption("Enter transactions from at least two different months.")

    initial_transactions = pd.DataFrame([
        {
            "date": pd.Timestamp("2026-01-05").date(),
            "type": "CREDIT",
            "amount": 25000.0,
            "category": "Salary",
            "description": "Monthly salary"
        },
        {
            "date": pd.Timestamp("2026-01-15").date(),
            "type": "DEBIT",
            "amount": 6000.0,
            "category": "Shopping",
            "description": "Monthly expenses"
        }
    ])

    with st.form("assessment_form"):
        transaction_data = st.data_editor(
            initial_transactions,
            num_rows="dynamic",
            use_container_width=True,
            hide_index=True,
            column_config={
                "type": st.column_config.SelectboxColumn(
                    "Type",
                    options=["CREDIT", "DEBIT"],
                    required=True
                ),
                "amount": st.column_config.NumberColumn(
                    "Amount (₹)",
                    min_value=0.01,
                    required=True
                )
            }
        )

        submitted = st.form_submit_button(
            "Assess User",
            use_container_width=True,
            type="primary"
        )

    if submitted:
        if not user_id.strip():
            st.error("Please enter a User ID.")

        elif transaction_data.empty:
            st.error("Please enter at least one transaction.")

        elif transaction_data.isnull().any().any():
            st.error("Please complete all transaction fields.")

        elif (transaction_data["amount"] <= 0).any():
            st.error("Transaction amounts must be positive.")

        else:
            payload = {
                "user_id": user_id.strip(),
                "transactions": [
                    {
                        "date": row["date"].isoformat(),
                        "type": row["type"],
                        "amount": float(row["amount"]),
                        "category": row["category"],
                        "description": row["description"]
                    }
                    for _, row in transaction_data.iterrows()
                ]
            }

            try:
                response = requests.post(
                    f"{API_URL}/assess",
                    json=payload,
                    timeout=30
                )

                if response.status_code == 200:
                    result = response.json()
                    st.session_state["latest_assessment"] = result
                    st.success("Assessment completed successfully!")

                else:
                    st.error(f"Assessment failed: {response.text}")

            except requests.exceptions.ConnectionError:
                st.error("Cannot connect to the BFSS API. Please start the FastAPI server.")

            except requests.exceptions.RequestException as error:
                st.error(f"Request error: {error}")

    # Display the latest assessment
    if "latest_assessment" in st.session_state:
        result = st.session_state["latest_assessment"]

        st.markdown("---")
        st.markdown("## Assessment Results")

        score = float(result["bfss"])
        behaviour = str(result["behaviour_label"])
        ml_prediction = str(result["ml_prediction"])

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("BFSS Score", f"{score:.2f} / 100")

        with col2:
            st.metric("Behavioural Category", behaviour)

        with col3:
            st.metric("ML Prediction", ml_prediction)

        st.markdown("### Behavioural Indicators")

        indicators = {
            "Spending Consistency": "spending_consistency",
            "Income Stability": "income_stability",
            "Transaction Regularity": "transaction_regularity",
            "Financial Discipline": "financial_discipline"
        }

        for label, key in indicators.items():
            value = float(result[key])
            st.write(f"**{label}: {value:.2f} / 100**")
            st.progress(max(0.0, min(1.0, value / 100)))

        st.markdown("### Machine Learning Information")
        accuracy = result.get("ml_test_accuracy")

        if accuracy is not None:
            st.info(
                f"Decision Tree test accuracy on the existing test split: "
                f"{accuracy}%"
            )

        st.caption(
            "Prototype note: ML categories are trained using BFSS-derived "
            "labels. This is not independently validated credit-risk prediction."
        )

# ==============================================================================
# PAGE 2: BEHAVIOURAL ANALYTICS
# ==============================================================================
elif page == "Behavioural Analytics":
    st.markdown(f"""
    <div class="executive-header">
        <h1>Behavioural Analytics & Cash-flow Dynamics</h1>
        <p>Granular empirical breakdown of transaction volumes, category allocations, and monthly cash balances for user: <strong>{selected_user}</strong></p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="kpi-card">', unsafe_allow_html=True)
        st.markdown("<div style='font-size:15px; font-weight:700; color:white; margin-bottom:14px;'>Monthly Outflow (Debit Trends)</div>", unsafe_allow_html=True)
        if HAS_PLOTLY and len(monthly_spend):
            fig_spd = px.bar(
                x=monthly_spend.index.astype(str),
                y=monthly_spend.values,
                labels={'x': 'Month', 'y': 'Amount (₹)'},
                color_discrete_sequence=['#3B82F6']
            )
            fig_spd.update_layout(
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font=dict(color="#94A3B8"),
                margin=dict(l=10, r=10, t=10, b=10),
                height=260,
                xaxis=dict(showgrid=False),
                yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.05)')
            )
            st.plotly_chart(fig_spd, use_container_width=True)
        else:
            st.bar_chart(monthly_spend)
        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="kpi-card">', unsafe_allow_html=True)
        st.markdown("<div style='font-size:15px; font-weight:700; color:white; margin-bottom:14px;'>Monthly Inflow (Credit Trends)</div>", unsafe_allow_html=True)
        if HAS_PLOTLY and len(monthly_income):
            fig_inc = px.bar(
                x=monthly_income.index.astype(str),
                y=monthly_income.values,
                labels={'x': 'Month', 'y': 'Amount (₹)'},
                color_discrete_sequence=['#10B981']
            )
            fig_inc.update_layout(
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font=dict(color="#94A3B8"),
                margin=dict(l=10, r=10, t=10, b=10),
                height=260,
                xaxis=dict(showgrid=False),
                yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.05)')
            )
            st.plotly_chart(fig_inc, use_container_width=True)
        else:
            st.bar_chart(monthly_income)
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div style="height: 20px;"></div>', unsafe_allow_html=True)
    
    col3, col4 = st.columns([1.2, 1.8])
    with col3:
        st.markdown('<div class="kpi-card">', unsafe_allow_html=True)
        st.markdown("<div style='font-size:15px; font-weight:700; color:white; margin-bottom:14px;'>Expenditure by Category</div>", unsafe_allow_html=True)
        cat_df = user_df[user_df["type"] == "DEBIT"].groupby("category")["amount"].sum().reset_index()
        if HAS_PLOTLY and not cat_df.empty:
            fig_pie = px.pie(
                cat_df,
                names='category',
                values='amount',
                hole=0.5,
                color_discrete_sequence=['#3B82F6', '#6366F1', '#06B6D4', '#F59E0B', '#10B981']
            )
            fig_pie.update_layout(
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font=dict(color="#94A3B8"),
                margin=dict(l=10, r=10, t=10, b=10),
                height=260,
                legend=dict(orientation="h", y=-0.1)
            )
            st.plotly_chart(fig_pie, use_container_width=True)
        else:
            st.dataframe(cat_df, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col4:
        st.markdown('<div class="kpi-card">', unsafe_allow_html=True)
        st.markdown("<div style='font-size:15px; font-weight:700; color:white; margin-bottom:14px;'>Transaction Audit Ledger</div>", unsafe_allow_html=True)
        display_df = user_df.sort_values("date", ascending=False).copy()
        display_df["amount"] = display_df["amount"].apply(lambda x: f"₹{x:,.2f}")
        st.dataframe(display_df, use_container_width=True, hide_index=True, height=250)
        st.markdown('</div>', unsafe_allow_html=True)



# ==============================================================================
# PAGE 3: EXPLAINABLE SCORE
# ==============================================================================
elif page == "Explainable Score":

    st.markdown(f"""
    <div class="executive-header">
        <h1>Explainable BFSS Assessment</h1>
        <p>Four equally weighted behavioural indicators explaining the score for
        <strong>{selected_user}</strong>: {bfss:.2f}/100.</p>
    </div>
    """, unsafe_allow_html=True)

    indicator_values = [
        spend_cons,
        cash_stab,
        regularity,
        financial_discipline
    ]

    indicator_names = [
        "Spending Consistency",
        "Income Stability",
        "Transaction Regularity",
        "Financial Discipline"
    ]

    contributions = [value * 0.25 for value in indicator_values]

    c1, c2 = st.columns([1.5, 1.0])

    with c1:
        st.markdown('<div class="kpi-card">', unsafe_allow_html=True)

        st.markdown(
            "<div style='font-size:15px;font-weight:700;color:white;margin-bottom:14px;'>BFSS Score Contribution</div>",
            unsafe_allow_html=True
        )

        if HAS_PLOTLY:
            fig_wf = go.Figure(go.Waterfall(
                name="BFSS Contributions",
                orientation="v",
                measure=["relative", "relative", "relative", "relative", "total"],
                x=indicator_names + ["BFSS Score"],
                y=contributions + [0],
                connector={"line": {"color": "#475569"}},
                increasing={"marker": {"color": "#3B82F6"}},
                totals={"marker": {"color": score_color}}
            ))

            fig_wf.update_layout(
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font=dict(color="#94A3B8"),
                margin=dict(l=20, r=20, t=20, b=20),
                height=320,
                yaxis=dict(
                    gridcolor='rgba(255,255,255,0.05)',
                    title="Score Contribution"
                )
            )

            st.plotly_chart(fig_wf, use_container_width=True)
        else:
            st.info("Plotly graph unavailable.")

        st.markdown('</div>', unsafe_allow_html=True)

    with c2:
        st.markdown('<div class="kpi-card">', unsafe_allow_html=True)

        st.markdown(
            "<div style='font-size:15px;font-weight:700;color:white;margin-bottom:14px;'>Indicator Breakdown</div>",
            unsafe_allow_html=True
        )

        for name, value, contribution in zip(
            indicator_names,
            indicator_values,
            contributions
        ):
            st.markdown(f"""
            <div style="margin-bottom:18px;">
                <div style="color:white;font-weight:600;font-size:13px;">
                    {name} (25%)
                </div>
                <div style="font-size:12px;color:#94A3B8;margin-top:5px;">
                    Indicator: {value:.2f}/100
                    | Contribution: {contribution:.2f} points
                </div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("### Scoring Methodology")

    st.info(
        "BFSS = (Spending Consistency × 0.25) + "
        "(Income Stability × 0.25) + "
        "(Transaction Regularity × 0.25) + "
        "(Financial Discipline × 0.25)"
    )

    st.caption(
        "This is a prototype behavioural assessment framework. "
        "Its scoring methodology is not independently validated "
        "as a creditworthiness measure."
    )




# ==============================================================================
# PAGE 4: SCORE SIMULATOR
# ==============================================================================
elif page == "Score Simulator":

    st.markdown("""
    <div class="executive-header">
        <h1>BFSS What-If Scenario Simulator</h1>
        <p>Explore how changes in four behavioural indicators affect the BFSS score.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Adjust Behavioural Indicators")

    sim_spend = st.slider(
        "Spending Consistency (25%)",
        0, 100, int(spend_cons)
    )

    sim_income = st.slider(
        "Income Stability (25%)",
        0, 100, int(cash_stab)
    )

    sim_regularity = st.slider(
        "Transaction Regularity (25%)",
        0, 100, int(regularity)
    )

    sim_discipline = st.slider(
        "Financial Discipline (25%)",
        0, 100, int(financial_discipline)
    )

    simulated_score = (
        sim_spend * 0.25
        + sim_income * 0.25
        + sim_regularity * 0.25
        + sim_discipline * 0.25
    )

    simulated_score = round(simulated_score, 2)

    if simulated_score >= 80:
        simulated_category = "Stable"
        simulated_color = "#10B981"
    elif simulated_score >= 65:
        simulated_category = "Moderate"
        simulated_color = "#F59E0B"
    else:
        simulated_category = "Unstable"
        simulated_color = "#EF4444"

    score_delta = simulated_score - bfss

    st.markdown("---")
    st.markdown("### Simulated Assessment")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Simulated BFSS",
            f"{simulated_score:.2f}/100",
            f"{score_delta:+.2f} points"
        )

    with col2:
        st.metric(
            "Simulated Category",
            simulated_category
        )

    with col3:
        st.metric(
            "Original BFSS",
            f"{bfss:.2f}/100"
        )

    if HAS_PLOTLY:
        fig_sim = create_score_gauge(
            simulated_score,
            "Simulated BFSS Score"
        )
        st.plotly_chart(
            fig_sim,
            use_container_width=True,
            config={"displayModeBar": False}
        )

    st.caption(
        "This is a hypothetical rule-based simulation using four equally "
        "weighted indicators. It does not represent a new API assessment "
        "or an ML prediction."
    )



# ==============================================================================
# PAGE 5: ML BENCHMARKS
# ==============================================================================
else:
    st.markdown("""
    <div class="executive-header">
        <h1>Machine Learning Model Evaluation</h1>
        <p>Decision Tree classification prototype and evaluation results.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Current Model")

    st.markdown('<div class="kpi-card">', unsafe_allow_html=True)

    st.markdown("**Decision Tree Classifier**")
    st.write("Model type: Supervised Machine Learning")
    st.write("Algorithm: Decision Tree")
    st.write("Maximum depth: 3")
    st.write("Random state: 42")
    st.write("Input features: Four BFSS behavioural indicators")
    st.write("Target classes: Stable, Moderate and Unstable")

    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("### Actual Model Evaluation")

    latest_result = st.session_state.get("latest_assessment")

    if latest_result and latest_result.get("ml_test_accuracy") is not None:
        accuracy = float(latest_result["ml_test_accuracy"])

        st.metric(
            "Decision Tree Test Accuracy",
            f"{accuracy:.2f}%"
        )

        st.caption(
            "This accuracy comes from the model's test split on the "
            "existing synthetic dataset."
        )
    else:
        st.info(
            "Submit a new user assessment to display the Decision Tree "
            "test accuracy returned by the backend."
        )

    st.markdown("### Future Model Experiments")

    future_models = pd.DataFrame({
        "Model": [
            "Random Forest",
            "Gradient Boosting",
            "XGBoost",
            "LightGBM"
        ],
        "Status": [
            "Not evaluated",
            "Not evaluated",
            "Not evaluated",
            "Not evaluated"
        ]
    })

    st.dataframe(
        future_models,
        use_container_width=True,
        hide_index=True
    )

    st.warning(
        "Research limitation: The current Decision Tree is trained using "
        "behavioural labels derived from BFSS score thresholds. Its "
        "accuracy measures reproduction of those labels, not independently "
        "validated creditworthiness prediction. The dataset is small and synthetic."
    )


# Footer
st.markdown("""
<div class="footer-bar">
    <div>BFSS Enterprise Risk Intelligence Portal • Version 2.4.0</div>
    <div>Strictly Confidential • Financial Analytics System</div>
</div>
""", unsafe_allow_html=True)
