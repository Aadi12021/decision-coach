import streamlit as st
from agents import analyze_decision

st.set_page_config(
    page_title="Decision Coach",
    page_icon="🧠",
    layout="wide",
)

st.markdown("""<style>
/* ── Force white text on every custom element ── */
.summary-hero, .summary-hero *,
.stat-block, .stat-block *,
.system-card, .system-card *,
.mediator-card, .mediator-card *,
.bias-item, .bias-item *,
.tension-box, .tension-box *,
.recommendation-box, .recommendation-box *,
.watchout-box, .watchout-box *,
.insight-block, .insight-block * {
    color: #f1f5f9 !important;
}

/* ── Summary hero ── */
.summary-hero {
    background: linear-gradient(135deg, #1e2a45 0%, #111827 100%);
    border-radius: 20px;
    padding: 2rem 2.5rem;
    border: 1px solid #2d4a7a;
    margin-bottom: 1.5rem;
}
.hero-recommendation {
    font-size: 1.15rem;
    line-height: 1.75;
    margin: 0.5rem 0 1.5rem;
}

/* ── Stat blocks inside hero ── */
.stat-row {
    display: flex;
    gap: 0.75rem;
    flex-wrap: wrap;
}
.stat-block {
    background: rgba(255,255,255,0.05);
    border-radius: 12px;
    padding: 0.875rem 1.25rem;
    flex: 1;
    min-width: 110px;
    border: 1px solid rgba(255,255,255,0.08);
    text-align: center;
}
.stat-label {
    font-size: 0.62rem;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: #64748b !important;
    margin: 0 0 0.35rem;
}
.stat-value {
    font-size: 0.95rem;
    font-weight: 800;
    letter-spacing: 0.04em;
    margin: 0;
}

/* ── System cards ── */
.system-card {
    background: #161622;
    border-radius: 16px;
    padding: 1.5rem;
    border: 1px solid #2a2a3d;
    height: 100%;
}
.s1-card { border-top: 3px solid #f4845f; }
.s2-card { border-top: 3px solid #5f8ff4; }

/* ── Mediator card ── */
.mediator-card {
    background: linear-gradient(135deg, #1a2035 0%, #111827 100%);
    border-radius: 16px;
    padding: 2rem;
    border: 1px solid #3d4f7c;
}

/* ── Insight blocks (intuition vs analysis) ── */
.insight-block {
    background: rgba(255,255,255,0.04);
    border-radius: 10px;
    padding: 1rem 1.25rem;
    flex: 1;
    border: 1px solid rgba(255,255,255,0.07);
}

/* ── Highlighted boxes ── */
.tension-box {
    background: rgba(168, 85, 247, 0.1);
    border-left: 4px solid #a855f7;
    border-radius: 8px;
    padding: 1rem 1.25rem;
    margin: 1rem 0;
}
.recommendation-box {
    background: rgba(34, 197, 94, 0.08);
    border-left: 4px solid #22c55e;
    border-radius: 8px;
    padding: 1.25rem;
    margin: 1rem 0;
}
.watchout-box {
    background: rgba(249, 115, 22, 0.08);
    border-left: 4px solid #f97316;
    border-radius: 8px;
    padding: 1rem 1.25rem;
    margin: 1rem 0;
}

/* ── Chips & badges ── */
.chip {
    display: inline-block;
    padding: 3px 12px;
    border-radius: 20px;
    font-size: 0.7rem;
    font-weight: 700;
    letter-spacing: 0.05em;
    margin: 2px;
}
.chip-high   { background: #166534; color: #bbf7d0 !important; }
.chip-medium { background: #78350f; color: #fef3c7 !important; }
.chip-low    { background: #7f1d1d; color: #fecaca !important; }

.tag {
    display: inline-block;
    padding: 2px 10px;
    border-radius: 20px;
    font-size: 0.68rem;
    font-weight: 600;
    margin: 2px;
    background: rgba(255,255,255,0.08);
    color: #cbd5e1 !important;
}

.bias-badge {
    display: inline-block;
    padding: 3px 10px;
    border-radius: 6px;
    font-size: 0.7rem;
    font-weight: 700;
    margin-right: 6px;
    vertical-align: middle;
}
.badge-high   { background: #ef4444; color: #fff !important; }
.badge-medium { background: #f97316; color: #fff !important; }
.badge-low    { background: #ca8a04; color: #fff !important; }

/* ── Bias item ── */
.bias-item {
    background: #161622;
    border-radius: 10px;
    padding: 1rem 1.25rem;
    margin: 0.5rem 0;
    border: 1px solid #2a2a3d;
}

/* ── Section label ── */
.section-label {
    font-size: 0.62rem;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: #64748b !important;
    margin: 0 0 0.4rem;
}
</style>""", unsafe_allow_html=True)

# ── Header ──────────────────────────────────────────────────────────────────
st.title("🧠 Decision Coach")
st.caption("Analyzes your decision through Kahneman & Tversky's dual-process theory")

st.divider()

# ── Input ───────────────────────────────────────────────────────────────────
decision_text = st.text_area(
    "What decision are you facing?",
    placeholder="e.g. Should I leave my stable job to join an early-stage startup?",
    height=100,
)

if st.button("Analyze Decision", type="primary", disabled=not decision_text.strip()):
    with st.spinner("Running dual-process analysis..."):
        results = analyze_decision(decision_text)

    s1 = results["system1"]
    s2 = results["system2"]
    biases = results["biases"]
    med = results["mediator"]

    # Derived values
    s1_verdict = s1.get("instinctive_recommendation", "—").upper()
    s2_verdict = s2.get("analytical_recommendation", "—").upper()
    overall_risk = biases.get("overall_risk", "—").upper()
    med_conf = med.get("confidence", "medium").lower()

    risk_colors = {"HIGH": "#ef4444", "MEDIUM": "#f97316", "LOW": "#22c55e"}
    s1_color = "#f4845f"
    s2_color = "#5f8ff4"
    risk_color = risk_colors.get(overall_risk, "#94a3b8")
    conf_colors = {"high": "#22c55e", "medium": "#f59e0b", "low": "#ef4444"}
    conf_color = conf_colors.get(med_conf, "#94a3b8")

    # ── 1. SUMMARY HERO ─────────────────────────────────────────────────────
    st.markdown(f"""
<div class="summary-hero">
  <p class="section-label">⚖️ Mediator's Recommendation</p>
  <p class="hero-recommendation">{med.get('recommendation', '')}</p>
  <div class="stat-row">
    <div class="stat-block">
      <p class="stat-label">Gut Says</p>
      <p class="stat-value" style="color:{s1_color} !important">{s1_verdict}</p>
    </div>
    <div class="stat-block">
      <p class="stat-label">Analysis Says</p>
      <p class="stat-value" style="color:{s2_color} !important">{s2_verdict}</p>
    </div>
    <div class="stat-block">
      <p class="stat-label">Bias Risk</p>
      <p class="stat-value" style="color:{risk_color} !important">{overall_risk}</p>
    </div>
    <div class="stat-block">
      <p class="stat-label">Confidence</p>
      <p class="stat-value" style="color:{conf_color} !important">{med_conf.upper()}</p>
    </div>
  </div>
  <div class="tension-box">
    <p class="section-label">Core Tension</p>
    <p style="margin:0;font-style:italic">{med.get('key_tension', '')}</p>
  </div>
</div>""", unsafe_allow_html=True)

    # ── 2. DUAL-PROCESS BREAKDOWN ────────────────────────────────────────────
    st.markdown("### Dual-Process Breakdown")

    col1, col2 = st.columns(2)

    with col1:
        s1_conf = s1.get("confidence", "medium").lower()
        drivers_html = "".join(f'<span class="tag">{d}</span>' for d in s1.get("key_drivers", []))
        st.markdown(f"""
<div class="system-card s1-card">
  <p class="section-label">⚡ System 1 — Intuitive</p>
  <p style="font-size:1rem;margin-bottom:0.25rem"><strong>{s1.get('gut_feeling', '')}</strong></p>
  <p style="font-size:0.9rem;color:#94a3b8 !important">{s1.get('emotional_response', '')}</p>
  <hr style="border-color:#2a2a3d;margin:1rem 0">
  <p class="section-label">Verdict</p>
  <p style="font-size:1.1rem;font-weight:800;color:{s1_color} !important;margin:0 0 1rem">{s1_verdict}</p>
  <p class="section-label">Confidence</p>
  <span class="chip chip-{s1_conf}">{s1_conf.upper()}</span>
  <p class="section-label" style="margin-top:1rem">Key Drivers</p>
  {drivers_html}
</div>""", unsafe_allow_html=True)

    with col2:
        s2_conf = s2.get("confidence", "medium").lower()
        pros_html = "".join(f"<li style='margin-bottom:4px'>{p}</li>" for p in s2.get("pros", []))
        cons_html = "".join(f"<li style='margin-bottom:4px'>{c}</li>" for c in s2.get("cons", []))
        considerations_html = "".join(
            f'<span class="tag">{c}</span>' for c in s2.get("key_considerations", [])
        )
        st.markdown(f"""
<div class="system-card s2-card">
  <p class="section-label">🔬 System 2 — Analytical</p>
  <p style="font-size:0.9rem;color:#94a3b8 !important">{s2.get('analysis', '')}</p>
  <hr style="border-color:#2a2a3d;margin:1rem 0">
  <p class="section-label">Verdict</p>
  <p style="font-size:1.1rem;font-weight:800;color:{s2_color} !important;margin:0 0 1rem">{s2_verdict}</p>
  <p class="section-label">Confidence</p>
  <span class="chip chip-{s2_conf}">{s2_conf.upper()}</span>
  <div style="display:flex;gap:1.5rem;margin-top:1rem">
    <div style="flex:1">
      <p class="section-label">Pros</p>
      <ul style="margin:0;padding-left:1.1rem;font-size:0.88rem">{pros_html}</ul>
    </div>
    <div style="flex:1">
      <p class="section-label">Cons</p>
      <ul style="margin:0;padding-left:1.1rem;font-size:0.88rem">{cons_html}</ul>
    </div>
  </div>
  <p class="section-label" style="margin-top:1rem">Key Considerations</p>
  {considerations_html}
</div>""", unsafe_allow_html=True)

    # ── 3. BIAS REPORT ───────────────────────────────────────────────────────
    st.markdown("### 🔍 Bias Report")

    risk_class = f"badge-{biases.get('overall_risk', 'medium').lower()}"
    st.markdown(
        f"<span class='bias-badge {risk_class}'>{overall_risk} RISK</span>"
        f"<span style='color:#94a3b8;font-size:0.9rem'> {biases.get('risk_summary', '')}</span>",
        unsafe_allow_html=True,
    )

    bias_cols = st.columns(min(len(biases.get("biases", [])), 3))
    for i, bias in enumerate(biases.get("biases", [])):
        sev = bias.get("severity", "medium").lower()
        with bias_cols[i % len(bias_cols)]:
            st.markdown(f"""
<div class="bias-item">
  <span class="bias-badge badge-{sev}">{bias.get('severity','').upper()}</span>
  <strong style="font-size:0.9rem">{bias.get('name','')}</strong>
  <p style="color:#64748b !important;font-size:0.72rem;margin:0.25rem 0 0">{bias.get('system','')}</p>
  <p style="font-size:0.85rem;margin:0.5rem 0 0;color:#94a3b8 !important">{bias.get('description','')}</p>
</div>""", unsafe_allow_html=True)

    # ── 4. FULL SYNTHESIS ────────────────────────────────────────────────────
    st.markdown("### ⚖️ Full Synthesis")

    blind_spots_html = "".join(
        f"<li style='margin-bottom:6px'>{b}</li>" for b in med.get("blind_spots", [])
    )
    watchouts_html = "".join(
        f"<li style='margin-bottom:6px'>{w}</li>" for w in med.get("watch_out_for", [])
    )

    st.markdown(f"""
<div class="mediator-card">
  <div style="display:flex;gap:1rem;margin-bottom:1.25rem">
    <div class="insight-block">
      <p class="section-label">What Intuition Gets Right</p>
      <p style="margin:0;font-size:0.9rem">{med.get('what_intuition_gets_right', '')}</p>
    </div>
    <div class="insight-block">
      <p class="section-label">What Analysis Gets Right</p>
      <p style="margin:0;font-size:0.9rem">{med.get('what_analysis_gets_right', '')}</p>
    </div>
  </div>
  <p class="section-label">Blind Spots</p>
  <ul style="padding-left:1.25rem;font-size:0.9rem;margin-bottom:1rem">{blind_spots_html}</ul>
  <div class="recommendation-box">
    <p class="section-label">Final Recommendation</p>
    <p style="margin:0;font-size:1.05rem;line-height:1.7">{med.get('recommendation', '')}</p>
  </div>
  <div class="watchout-box">
    <p class="section-label">Watch Out For</p>
    <ul style="margin:0;padding-left:1.25rem;font-size:0.9rem">{watchouts_html}</ul>
  </div>
</div>""", unsafe_allow_html=True)
