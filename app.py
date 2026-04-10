"""
PromptCost — LLM Cost Comparator
Paste a prompt. See what it costs across every major LLM.
Built by Bhavya Sheth | github.com/BhavyaSheth3294/PromptCost
"""

import streamlit as st
import os

st.set_page_config(page_title="PromptCost — LLM Cost Comparator", page_icon="💸", layout="wide", initial_sidebar_state="collapsed")

# ── Pricing Database (per 1M tokens, USD) ────────────────────────────────────
# Last updated April 2026 — verify at provider pricing pages
MODELS = {
    "Claude Opus 4.6":    {"provider": "Anthropic", "input": 15.00, "output": 75.00, "context": "200K", "speed": "Medium",   "quality": 99, "color": "#d97706"},
    "Claude Sonnet 4.6":  {"provider": "Anthropic", "input": 3.00,  "output": 15.00, "context": "200K", "speed": "Fast",     "quality": 96, "color": "#d97706"},
    "Claude Haiku 4.5":   {"provider": "Anthropic", "input": 0.80,  "output": 4.00,  "context": "200K", "speed": "Very Fast","quality": 88, "color": "#d97706"},
    "GPT-4o":             {"provider": "OpenAI",    "input": 2.50,  "output": 10.00, "context": "128K", "speed": "Fast",     "quality": 93, "color": "#10a37f"},
    "GPT-4o mini":        {"provider": "OpenAI",    "input": 0.15,  "output": 0.60,  "context": "128K", "speed": "Very Fast","quality": 82, "color": "#10a37f"},
    "o1":                 {"provider": "OpenAI",    "input": 15.00, "output": 60.00, "context": "200K", "speed": "Slow",     "quality": 97, "color": "#10a37f"},
    "Gemini 2.0 Pro":     {"provider": "Google",    "input": 1.25,  "output": 5.00,  "context": "2M",   "speed": "Fast",     "quality": 92, "color": "#4285f4"},
    "Gemini 2.0 Flash":   {"provider": "Google",    "input": 0.10,  "output": 0.40,  "context": "1M",   "speed": "Very Fast","quality": 85, "color": "#4285f4"},
    "Llama 3.3 70B":      {"provider": "Meta",      "input": 0.59,  "output": 0.79,  "context": "128K", "speed": "Fast",     "quality": 86, "color": "#0866ff"},
    "Mistral Large 2":    {"provider": "Mistral",   "input": 2.00,  "output": 6.00,  "context": "128K", "speed": "Fast",     "quality": 89, "color": "#fa520f"},
    "DeepSeek V3":        {"provider": "DeepSeek",  "input": 0.27,  "output": 1.10,  "context": "128K", "speed": "Fast",     "quality": 90, "color": "#5e3eff"},
}

# ── Styling ──────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600;700&family=Inter:wght@400;500;600;700&display=swap');
    .stApp { background: #f0fdfa; color: #042f2e; }
    .main .block-container { max-width: 1150px; padding-top: 2rem; }
    .hero-title {
        font-family: 'JetBrains Mono', monospace; font-size: 2.8rem; font-weight: 700;
        letter-spacing: -1px;
        background: linear-gradient(135deg, #0d9488, #0891b2, #6366f1);
        -webkit-background-clip: text; -webkit-text-fill-color: transparent;
        margin-bottom: 0; line-height: 1.1;
    }
    .hero-sub { font-family: 'Inter', sans-serif; font-size: 1.05rem; color: #64748b; margin-top: 8px; margin-bottom: 2rem; }
    .stTextArea > div > div > textarea, .stTextInput > div > div > input {
        background: #ffffff !important; border: 1px solid #ccfbf1 !important;
        border-radius: 8px !important; color: #042f2e !important;
        font-family: 'Inter', sans-serif !important; font-size: 0.95rem !important;
    }
    .stTextArea > div > div > textarea:focus, .stTextInput > div > div > input:focus {
        border-color: #0d9488 !important; box-shadow: 0 0 0 2px rgba(13,148,136,0.15) !important;
    }
    .stButton > button {
        background: linear-gradient(135deg, #0d9488, #0891b2) !important; color: white !important;
        border: none !important; border-radius: 8px !important;
        font-family: 'JetBrains Mono', monospace !important; font-weight: 700 !important;
        font-size: 0.9rem !important; letter-spacing: 1px !important; text-transform: uppercase !important;
        padding: 12px 32px !important;
    }
    .stButton > button:hover { transform: translateY(-1px); box-shadow: 0 4px 20px rgba(13,148,136,0.3) !important; }
    .section-header {
        font-family: 'JetBrains Mono', monospace; font-size: 0.75rem; font-weight: 700;
        letter-spacing: 2px; text-transform: uppercase; color: #0f766e;
        margin-bottom: 16px; padding-bottom: 8px; border-bottom: 2px solid #ccfbf1;
    }
    .winner-box {
        background: linear-gradient(135deg, #ffffff, #f0fdfa);
        border: 2px solid #0d9488; border-radius: 12px; padding: 24px; margin-bottom: 20px;
        box-shadow: 0 4px 20px rgba(13,148,136,0.12);
    }
    .winner-label { font-family: 'JetBrains Mono', monospace; font-size: 0.7rem; font-weight: 700; letter-spacing: 2px; color: #0d9488; text-transform: uppercase; }
    .winner-name { font-family: 'JetBrains Mono', monospace; font-size: 2rem; font-weight: 700; color: #042f2e; margin: 4px 0; }
    .winner-stat { font-family: 'Inter', sans-serif; font-size: 0.9rem; color: #475569; }
    .stat-box {
        text-align: center; padding: 18px 12px; background: #ffffff;
        border: 1px solid #ccfbf1; border-radius: 8px; box-shadow: 0 1px 3px rgba(0,0,0,0.03);
    }
    .stat-value { font-family: 'JetBrains Mono', monospace; font-size: 1.5rem; font-weight: 700; color: #0d9488; }
    .stat-label { font-family: 'Inter', sans-serif; font-size: 0.7rem; color: #64748b; text-transform: uppercase; letter-spacing: 1px; margin-top: 4px; }
    .model-row {
        background: #ffffff; border: 1px solid #ccfbf1; border-radius: 8px;
        padding: 14px 18px; margin-bottom: 8px; display: grid;
        grid-template-columns: 2fr 1fr 1fr 1fr 1fr 2fr; gap: 12px; align-items: center;
        box-shadow: 0 1px 2px rgba(0,0,0,0.03);
    }
    .model-row-cheapest { border: 2px solid #0d9488; background: #f0fdfa; }
    .model-name { font-family: 'JetBrains Mono', monospace; font-size: 0.88rem; font-weight: 700; color: #042f2e; }
    .model-provider { font-family: 'Inter', sans-serif; font-size: 0.72rem; color: #64748b; margin-top: 2px; }
    .model-cell { font-family: 'JetBrains Mono', monospace; font-size: 0.85rem; color: #042f2e; }
    .model-cost { font-family: 'JetBrains Mono', monospace; font-size: 0.95rem; font-weight: 700; color: #0d9488; }
    .quality-bar-container { background: #e2e8f0; border-radius: 4px; height: 8px; overflow: hidden; }
    .quality-bar { height: 100%; background: linear-gradient(90deg, #0d9488, #0891b2); border-radius: 4px; }
    .insight-card {
        background: #ffffff; border-left: 4px solid #0d9488; border-top: 1px solid #ccfbf1;
        border-right: 1px solid #ccfbf1; border-bottom: 1px solid #ccfbf1;
        border-radius: 8px; padding: 16px; margin-bottom: 10px;
    }
    .insight-title { font-family: 'JetBrains Mono', monospace; font-size: 0.78rem; font-weight: 700; color: #0d9488; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 6px; }
    .insight-text { font-family: 'Inter', sans-serif; font-size: 0.9rem; color: #334155; line-height: 1.6; }
    .footer { text-align: center; padding: 40px 0 20px; font-family: 'JetBrains Mono', monospace; font-size: 0.7rem; color: #94a3b8; letter-spacing: 1px; }
    #MainMenu, footer, header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)


def estimate_tokens(text: str) -> int:
    """Rough estimate: ~4 chars per token (industry approximation)."""
    return max(1, len(text) // 4)


def calculate_cost(input_tokens: int, output_tokens: int, model_data: dict) -> float:
    """Cost per single call in USD."""
    return (input_tokens / 1_000_000) * model_data["input"] + (output_tokens / 1_000_000) * model_data["output"]


def main():
    st.markdown("""
    <div class="hero-title">PromptCost</div>
    <div class="hero-sub">
        Paste a prompt. See what it costs across every major LLM. Stop overpaying for AI.
    </div>
    """, unsafe_allow_html=True)

    # Input section
    st.markdown("""<div class="section-header">📝 YOUR PROMPT</div>""", unsafe_allow_html=True)

    samples = {
        "Customer support reply": "You are a customer support agent for a SaaS company. A user wrote: 'I've been charged twice for my subscription this month and I'm really frustrated. Please fix this immediately or I'm cancelling.' Write a calm, empathetic response that acknowledges the issue, apologizes, and explains next steps.",
        "Code review": "Review this Python function and suggest improvements for performance, readability, and best practices:\n\ndef get_user_data(uid):\n    users = db.query('SELECT * FROM users')\n    for u in users:\n        if u['id'] == uid:\n            return u\n    return None",
        "Blog post draft": "Write a 500-word blog post about why product managers should learn the basics of system design. Include 3 concrete examples and a call to action at the end.",
    }

    sc1, sc2, sc3 = st.columns(3)
    selected_sample = None
    with sc1:
        if st.button("💬 Customer support reply", use_container_width=True): selected_sample = samples["Customer support reply"]
    with sc2:
        if st.button("👨‍💻 Code review", use_container_width=True): selected_sample = samples["Code review"]
    with sc3:
        if st.button("✍️ Blog post draft", use_container_width=True): selected_sample = samples["Blog post draft"]

    prompt = st.text_area("Prompt", value=selected_sample if selected_sample else "", height=160,
                          placeholder="Paste your prompt here...", label_visibility="collapsed")

    col_out, col_calls = st.columns(2)
    with col_out:
        expected_output = st.number_input("Expected output length (tokens)", min_value=10, max_value=10000, value=500, step=50)
    with col_calls:
        monthly_calls = st.number_input("Monthly call volume", min_value=1, max_value=10_000_000, value=10_000, step=1000)

    if not prompt.strip():
        st.info("👆 Paste a prompt or pick a sample to compare costs across 11 LLMs")
        st.stop()

    input_tokens = estimate_tokens(prompt)

    # Stats row
    s1, s2, s3, s4 = st.columns(4)
    with s1: st.markdown(f'<div class="stat-box"><div class="stat-value">{input_tokens:,}</div><div class="stat-label">Input Tokens</div></div>', unsafe_allow_html=True)
    with s2: st.markdown(f'<div class="stat-box"><div class="stat-value">{expected_output:,}</div><div class="stat-label">Output Tokens</div></div>', unsafe_allow_html=True)
    with s3: st.markdown(f'<div class="stat-box"><div class="stat-value">{monthly_calls:,}</div><div class="stat-label">Monthly Calls</div></div>', unsafe_allow_html=True)
    with s4: st.markdown(f'<div class="stat-box"><div class="stat-value">{len(MODELS)}</div><div class="stat-label">Models Compared</div></div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Calculate costs
    results = []
    for name, data in MODELS.items():
        cost_per_call = calculate_cost(input_tokens, expected_output, data)
        results.append({"name": name, "data": data, "cost_per_call": cost_per_call, "monthly_cost": cost_per_call * monthly_calls})

    results.sort(key=lambda x: x["cost_per_call"])
    cheapest = results[0]
    most_expensive = results[-1]
    savings_pct = ((most_expensive["cost_per_call"] - cheapest["cost_per_call"]) / most_expensive["cost_per_call"]) * 100
    savings_monthly = most_expensive["monthly_cost"] - cheapest["monthly_cost"]

    # Winner box
    st.markdown(f"""
    <div class="winner-box">
        <div class="winner-label">🏆 CHEAPEST OPTION</div>
        <div class="winner-name">{cheapest['name']}</div>
        <div class="winner-stat">
            <strong>${cheapest['cost_per_call']:.6f}</strong> per call &nbsp;·&nbsp;
            <strong>${cheapest['monthly_cost']:,.2f}</strong>/month at {monthly_calls:,} calls &nbsp;·&nbsp;
            Quality score: <strong>{cheapest['data']['quality']}/100</strong>
        </div>
        <div class="winner-stat" style="margin-top: 8px; color: #0d9488; font-weight: 600;">
            💰 Save ${savings_monthly:,.2f}/month ({savings_pct:.0f}% cheaper) vs {most_expensive['name']}
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Comparison table
    st.markdown("""<div class="section-header">📊 FULL COMPARISON</div>""", unsafe_allow_html=True)
    st.markdown("""
    <div class="model-row" style="background: #042f2e; color: #ccfbf1; border: none;">
        <div style="font-family: 'JetBrains Mono', monospace; font-size: 0.7rem; font-weight: 700; letter-spacing: 1px;">MODEL</div>
        <div style="font-family: 'JetBrains Mono', monospace; font-size: 0.7rem; font-weight: 700; letter-spacing: 1px;">CONTEXT</div>
        <div style="font-family: 'JetBrains Mono', monospace; font-size: 0.7rem; font-weight: 700; letter-spacing: 1px;">SPEED</div>
        <div style="font-family: 'JetBrains Mono', monospace; font-size: 0.7rem; font-weight: 700; letter-spacing: 1px;">PER CALL</div>
        <div style="font-family: 'JetBrains Mono', monospace; font-size: 0.7rem; font-weight: 700; letter-spacing: 1px;">MONTHLY</div>
        <div style="font-family: 'JetBrains Mono', monospace; font-size: 0.7rem; font-weight: 700; letter-spacing: 1px;">QUALITY</div>
    </div>
    """, unsafe_allow_html=True)

    for i, r in enumerate(results):
        row_class = "model-row model-row-cheapest" if i == 0 else "model-row"
        st.markdown(f"""
        <div class="{row_class}">
            <div>
                <div class="model-name">{r['name']}</div>
                <div class="model-provider">{r['data']['provider']}</div>
            </div>
            <div class="model-cell">{r['data']['context']}</div>
            <div class="model-cell">{r['data']['speed']}</div>
            <div class="model-cost">${r['cost_per_call']:.6f}</div>
            <div class="model-cost">${r['monthly_cost']:,.2f}</div>
            <div>
                <div class="quality-bar-container"><div class="quality-bar" style="width: {r['data']['quality']}%;"></div></div>
                <div style="font-family: 'JetBrains Mono', monospace; font-size: 0.7rem; color: #64748b; margin-top: 4px;">{r['data']['quality']}/100</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Insights
    st.markdown("""<div class="section-header">💡 INSIGHTS</div>""", unsafe_allow_html=True)

    # Best quality-per-dollar
    qpd_results = sorted(results, key=lambda x: -(x["data"]["quality"] / max(x["cost_per_call"], 0.0000001)))
    best_value = qpd_results[0]
    premium = sorted(results, key=lambda x: -x["data"]["quality"])[0]
    annual_savings = savings_monthly * 12

    insights = [
        ("Best quality per dollar", f"{best_value['name']} delivers {best_value['data']['quality']}/100 quality at ${best_value['cost_per_call']:.6f}/call — the best value if you care about both cost and output quality."),
        ("Premium pick", f"{premium['name']} has the highest quality score ({premium['data']['quality']}/100) but costs ${premium['monthly_cost']:,.2f}/month at your volume. Worth it only for tasks where accuracy is critical."),
        ("Annual savings", f"Switching from {most_expensive['name']} to {cheapest['name']} saves ${annual_savings:,.2f}/year at {monthly_calls:,} calls/month."),
        ("Quality vs cost trade-off", f"The {savings_pct:.0f}% cost gap between cheapest and most expensive models represents only a {most_expensive['data']['quality'] - cheapest['data']['quality']}-point quality difference. Often not worth paying for."),
    ]
    for title, text in insights:
        st.markdown(f'<div class="insight-card"><div class="insight-title">{title}</div><div class="insight-text">{text}</div></div>', unsafe_allow_html=True)

    st.markdown("""<div class="footer">PROMPTCOST — PRICING DATA AS OF APRIL 2026 · OPEN SOURCE ON GITHUB</div>""", unsafe_allow_html=True)


if __name__ == "__main__":
    main()
