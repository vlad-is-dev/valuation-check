"""
ValuationCheck — AI Startup Valuation Calculator
Built by Vladislav Yakunin · https://github.com/vlad-is-dev
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# ============================================================
# Page configuration
# ============================================================
st.set_page_config(
    page_title="ValuationCheck — AI Startup Valuation Calculator",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ============================================================
# Valuation logic — ARR multiples + adjustment factors
# Based on observed European AI funding rounds 2020-2025
# ============================================================
STAGE_MULTIPLES = {
    "Seed": (15, 30),
    "Series A": (20, 40),
    "Series B": (15, 25),
    "Series C": (12, 20),
    "Growth (Series D+)": (8, 15),
}

SUBDOMAIN_PREMIUM = {
    "Foundation Models": 1.50,
    "AI Agents": 1.40,
    "Code Generation": 1.30,
    "Generative AI": 1.30,
    "AI Infrastructure": 1.20,
    "Defense AI": 1.20,
    "Autonomous Vehicles": 1.20,
    "Healthcare AI": 1.15,
    "Drug Discovery": 1.15,
    "Bio AI": 1.10,
    "Synthetic Media": 1.10,
    "Voice AI": 1.10,
    "AI Safety": 1.10,
    "AI Translation": 1.00,
    "Computer Vision": 1.00,
    "Conversational AI": 1.00,
    "Cybersecurity AI": 1.00,
    "AI Automation": 1.00,
    "Quantum AI": 1.00,
    "AI Analytics": 0.95,
    "Process Automation": 0.90,
    "Education AI": 0.90,
    "HR AI": 0.85,
}

COUNTRY_PREMIUM = {
    "France": 1.05,
    "UK": 1.00,
    "Germany": 1.00,
    "Sweden": 0.90,
    "Switzerland": 0.90,
    "Netherlands": 0.85,
    "Belgium": 0.85,
    "Spain": 0.80,
    "Italy": 0.80,
    "Other EU": 0.75,
}


def growth_factor(growth_rate: float) -> float:
    """Map YoY growth rate to a valuation multiplier."""
    if growth_rate >= 200:
        return 1.50
    if growth_rate >= 100:
        return 1.30
    if growth_rate >= 50:
        return 1.10
    if growth_rate >= 20:
        return 1.00
    return 0.80


def calculate_valuation(arr_musd, growth_rate, stage, subdomain, country):
    """Returns (low, mid, high) estimated valuation in USD millions."""
    low_mult, high_mult = STAGE_MULTIPLES[stage]
    mid_mult = (low_mult + high_mult) / 2

    g = growth_factor(growth_rate)
    s = SUBDOMAIN_PREMIUM.get(subdomain, 1.0)
    c = COUNTRY_PREMIUM.get(country, 0.85)
    factor = g * s * c

    base_arr = max(arr_musd, 0.5)  # floor for pre-revenue

    return (
        round(base_arr * low_mult * factor, 1),
        round(base_arr * mid_mult * factor, 1),
        round(base_arr * high_mult * factor, 1),
    )


# ============================================================
# Data loading
# ============================================================
@st.cache_data
def load_comparables():
    df = pd.read_csv("data/comparables.csv", parse_dates=["announcement_date"])
    df["year"] = df["announcement_date"].dt.year
    return df


def find_comparables(df, stage, subdomain, country, top_n=5):
    """Score deals by similarity to user's inputs."""
    scored = df.copy()
    scored["match_score"] = 0
    # Allow Series C → matches both "Series C" and "Growth (Series D+)" loosely
    if stage == "Growth (Series D+)":
        scored.loc[scored["stage"].isin(["Series D", "Series E", "Series F"]), "match_score"] += 3
    else:
        scored.loc[scored["stage"] == stage, "match_score"] += 3
    scored.loc[scored["subdomain"] == subdomain, "match_score"] += 2
    scored.loc[scored["country"] == country, "match_score"] += 1

    return (
        scored[scored["match_score"] > 0]
        .sort_values(["match_score", "amount_usd_millions"], ascending=[False, False])
        .head(top_n)
    )


# ============================================================
# Header
# ============================================================
st.title("🎯 ValuationCheck")
st.markdown(
    "**AI-powered valuation calculator for European AI startups**  \n"
    "Compare your venture to **50+ real funding rounds** from 2020–2025"
)
st.markdown("---")

# ============================================================
# Sidebar — user inputs
# ============================================================
st.sidebar.title("📊 Your startup")
st.sidebar.caption("Tell me about your venture")

stage = st.sidebar.selectbox(
    "💎 Funding stage",
    list(STAGE_MULTIPLES.keys()),
    index=1,
    help="Where you are in the funding journey. Drives the base ARR multiple.",
)

subdomain = st.sidebar.selectbox(
    "🤖 AI subdomain",
    sorted(SUBDOMAIN_PREMIUM.keys()),
    index=sorted(SUBDOMAIN_PREMIUM.keys()).index("AI Agents"),
    help="What kind of AI you build. Foundation Models and AI Agents currently command the highest multiples.",
)

country = st.sidebar.selectbox(
    "🌍 HQ country",
    list(COUNTRY_PREMIUM.keys()),
    help="Where the company is headquartered. France, UK, and Germany trade at the highest multiples.",
)

arr_musd = st.sidebar.number_input(
    "💰 Current ARR (USD millions)",
    min_value=0.0,
    max_value=500.0,
    value=2.0,
    step=0.5,
    help="Annual Recurring Revenue. If pre-revenue, leave as 0.5.",
)

growth_rate = st.sidebar.slider(
    "📈 YoY growth rate (%)",
    min_value=0,
    max_value=500,
    value=120,
    step=10,
    help="Year-over-year revenue growth. 100%+ is venture-scale; 200%+ triggers premium pricing.",
)

team_size = st.sidebar.number_input(
    "👥 Team size",
    min_value=1,
    max_value=10_000,
    value=12,
    step=1,
)

founded_year = st.sidebar.number_input(
    "📅 Year founded",
    min_value=2010,
    max_value=2026,
    value=2023,
    step=1,
)

st.sidebar.markdown("---")
st.sidebar.caption(
    "Built by [Vladislav Yakunin](https://github.com/vlad-is-dev) · "
    "**Not financial advice** — educational & exploratory use only."
)

# ============================================================
# Main display — valuation card
# ============================================================
low, mid, high = calculate_valuation(arr_musd, growth_rate, stage, subdomain, country)
implied_multiple = mid / max(arr_musd, 0.5)

st.markdown("### 💎 Your estimated valuation range")

col1, col2, col3 = st.columns(3)
with col1:
    st.metric(
        "Low estimate",
        f"${low:,.1f}M",
        help="Conservative case — bottom of the typical multiple band.",
    )
with col2:
    st.metric(
        "Most likely",
        f"${mid:,.1f}M",
        delta=f"≈ {implied_multiple:.1f}× ARR",
        help="Midpoint of the multiple range, adjusted for your growth, subdomain, and country.",
    )
with col3:
    st.metric(
        "High estimate",
        f"${high:,.1f}M",
        help="Optimistic case — top of the typical multiple band.",
    )

# Show breakdown of adjustments
g_factor = growth_factor(growth_rate)
s_factor = SUBDOMAIN_PREMIUM.get(subdomain, 1.0)
c_factor = COUNTRY_PREMIUM.get(country, 0.85)

st.markdown(
    f"""
    <div style="background-color: #f0f2f6; padding: 16px; border-radius: 8px; border-left: 4px solid #003399;">
    <b>Adjustments applied to base {stage} multiple:</b><br>
    🚀 Growth ({growth_rate}% YoY): <code>×{g_factor:.2f}</code> ·
    🤖 {subdomain}: <code>×{s_factor:.2f}</code> ·
    🌍 {country}: <code>×{c_factor:.2f}</code>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown("")

# ============================================================
# Visual: where you sit vs comparable deals
# ============================================================
st.markdown("### 📍 Where you sit on the European AI map")

df = load_comparables()

# Position user vs all comparables in same stage (or growth bucket)
if stage == "Growth (Series D+)":
    similar = df[df["stage"].isin(["Series D", "Series E", "Series F"])].copy()
    stage_label = "Series D+"
else:
    similar = df[df["stage"] == stage].copy()
    stage_label = stage

if len(similar) > 0:
    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=similar["amount_usd_millions"],
            y=similar["subdomain"],
            mode="markers",
            name="Real deals",
            marker=dict(
                size=14,
                color="#003399",
                opacity=0.55,
                line=dict(color="white", width=1),
            ),
            text=similar["company_name"] + " (" + similar["country"] + ", " + similar["year"].astype(str) + ")",
            hovertemplate="<b>%{text}</b><br>$%{x:,.0f}M raised<br>Subdomain: %{y}<extra></extra>",
        )
    )

    fig.add_trace(
        go.Scatter(
            x=[mid],
            y=[subdomain],
            mode="markers+text",
            name="Your startup",
            marker=dict(size=26, color="#FF4B4B", symbol="star", line=dict(color="white", width=2)),
            text=["YOU"],
            textposition="top center",
            textfont=dict(size=14, color="#FF4B4B"),
            hovertemplate=f"<b>Your startup</b><br>${mid:,.1f}M estimated valuation<extra></extra>",
        )
    )

    fig.update_layout(
        template="plotly_white",
        height=480,
        xaxis_title="Round size / valuation (USD millions, log scale)",
        yaxis_title="AI subdomain",
        xaxis_type="log",
        title=f"Your valuation vs {len(similar)} comparable {stage_label} European AI deals",
        showlegend=True,
        legend=dict(orientation="h", y=-0.18),
    )
    st.plotly_chart(fig, use_container_width=True)
else:
    st.info(f"No comparable deals in the dataset for {stage}. Try a different stage.")

# ============================================================
# Comparables table
# ============================================================
st.markdown("### 🔍 Your closest comparables")
st.caption(
    "Ranked by similarity to your inputs (matched on stage, subdomain, country). "
    "These are real European AI funding rounds with disclosed amounts."
)

comparables = find_comparables(df, stage, subdomain, country, top_n=8)

if len(comparables) > 0:
    display_df = comparables[
        ["company_name", "country", "subdomain", "stage", "amount_usd_millions", "announcement_date", "lead_investor"]
    ].copy()
    display_df.columns = ["Company", "Country", "Subdomain", "Stage", "Raised ($M)", "Date", "Lead investor"]
    display_df["Date"] = pd.to_datetime(display_df["Date"]).dt.strftime("%b %Y")

    st.dataframe(
        display_df,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Raised ($M)": st.column_config.NumberColumn(format="$%.0fM"),
        },
    )
else:
    st.info("No comparable deals found. Try broader filters.")

# ============================================================
# Methodology — expandable
# ============================================================
with st.expander("📐 How this works — methodology and assumptions", expanded=False):
    st.markdown(
        f"""
        ### Approach: ARR Multiple × Adjustment factors

        The valuation estimate uses a **revenue multiple approach** common in early-stage venture capital,
        adjusted by four factors derived from observed European AI deals 2020–2025.

        **Step 1 — Base ARR multiple by stage**

        | Stage | Multiple range |
        |---|---|
        | Seed | 15–30× ARR |
        | Series A | 20–40× ARR |
        | Series B | 15–25× ARR |
        | Series C | 12–20× ARR |
        | Growth (Series D+) | 8–15× ARR |

        *(Earlier stages = higher multiples because investors are paying for future potential, not current revenue.)*

        **Step 2 — Growth premium**

        High-growth startups trade at premium multiples. Your growth rate of **{growth_rate}% YoY**
        applies a factor of **×{g_factor:.2f}**.

        | Growth rate | Factor |
        |---|---|
        | ≥ 200% YoY | ×1.50 |
        | 100–199% | ×1.30 |
        | 50–99% | ×1.10 |
        | 20–49% | ×1.00 |
        | < 20% | ×0.80 |

        **Step 3 — Subdomain factor**

        Foundation Models (Mistral, Aleph Alpha) and AI Agents (H Company, Lovable) currently
        command the highest multiples in Europe. HR-tech and Process Automation are at the lower end.

        Your subdomain **{subdomain}** applies a factor of **×{s_factor:.2f}**.

        **Step 4 — Country factor**

        France slightly leads (Mistral/Hugging Face/Owkin effect). UK and Germany trade at parity.
        Smaller ecosystems trade at a discount due to less competitive deal flow.

        Your country **{country}** applies a factor of **×{c_factor:.2f}**.

        ### Your inputs

        - Stage: **{stage}** (base multiple {STAGE_MULTIPLES[stage][0]}–{STAGE_MULTIPLES[stage][1]}× ARR)
        - Subdomain: **{subdomain}**
        - Country: **{country}**
        - ARR: **${arr_musd:.1f}M**
        - Growth: **{growth_rate}% YoY**
        - Team: **{team_size}** people · Founded **{founded_year}**

        ### Caveats — what this tool does NOT capture

        - Founder track record and reputation
        - Team strength and prior exits
        - Competitive landscape (incumbents, market positioning)
        - Market timing and macro conditions
        - Unit economics beyond ARR (gross margin, CAC, retention)
        - Strategic value to a specific acquirer
        - Negotiation dynamics

        Real funding rounds depend on dozens of factors no simple formula can capture.
        Treat this output as a **directional sanity check**, not a binding number.

        ### Data sources

        The 51 comparable deals come from public reports: Dealroom annual reports, Sifted (FT),
        TechCrunch, company press releases, and Crunchbase free tier. Sister project:
        [vlad-is-dev/eu-ai-funding-analysis](https://github.com/vlad-is-dev/eu-ai-funding-analysis).
        """
    )

# ============================================================
# Footer
# ============================================================
st.markdown("---")
st.markdown(
    """
    <div style="text-align: center; color: #888; font-size: 0.85em;">
    Built with ❤️ in Frankfurt (Oder) · Data: 51 European AI funding rounds 2020–2025 ·
    <a href="https://github.com/vlad-is-dev/valuation-check" target="_blank">GitHub</a> ·
    <a href="https://www.linkedin.com/in/vladislav-yakunin/" target="_blank">LinkedIn</a>
    <br>
    <b>Not financial advice.</b> For educational and exploratory use only.
    </div>
    """,
    unsafe_allow_html=True,
)
