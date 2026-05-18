# Decision Coach — Claude Code Context

## What this project is
A multi-agent Streamlit app that analyzes decisions through Kahneman & Tversky's dual-process theory. Four Claude agents run in a staged pipeline: System 1 (intuitive) and System 2 (analytical) fire in parallel, then a Bias Scanner agent analyzes both outputs, then a Mediator agent synthesizes everything into a structured recommendation.

## How to run
```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY=sk-ant-...
streamlit run app.py
```

## File structure
```
decision_coach/
├── app.py           # Streamlit UI — all rendering logic
├── agents.py        # All agent prompts, agent functions, and the orchestrator
├── requirements.txt
└── CLAUDE.md        # This file
```

## Architecture
```
User Input
    │
    ├──────────────────────────┐
    ▼                          ▼
run_system1()            run_system2()         ← parallel via ThreadPoolExecutor
(fast / intuitive)       (slow / analytical)
    │                          │
    └──────────┬───────────────┘
               ▼
        run_bias_scanner()                     ← sequential, depends on S1+S2
               │
               ▼
        run_mediator()                         ← sequential, depends on all above
               │
               ▼
        dict returned to app.py for rendering
```

The orchestrator is `analyze_decision()` in agents.py. It returns:
```python
{
    "system1": {...},   # gut_feeling, emotional_response, instinctive_recommendation, confidence, key_drivers
    "system2": {...},   # analysis, pros, cons, analytical_recommendation, confidence, key_considerations
    "biases":  {...},   # biases list (name, system, description, severity), overall_risk, risk_summary
    "mediator": {...},  # key_tension, what_intuition_gets_right, what_analysis_gets_right, blind_spots, recommendation, watch_out_for, confidence
}
```

## Key conventions
- **Model:** `claude-sonnet-4-6` throughout
- All agents return strict JSON — prompts end with "Return ONLY a JSON object... no markdown, no preamble." Responses are parsed with `json.loads(response.content[0].text)`
- **Parallelism:** S1 + S2 use `concurrent.futures.ThreadPoolExecutor(max_workers=2)` — do not make them sequential
- No state between runs — each `analyze_decision()` call is fully self-contained
- Styling lives entirely in a `st.markdown("""<style>...</style>""")` block at the top of `app.py` — CSS class names are: `system-card`, `s1-card`, `s2-card`, `mediator-card`, `chip`, `chip-high/medium/low`, `bias-badge`, `badge-high/medium/low`, `tension-box`, `recommendation-box`, `watchout-box`, `section-label`

## Things that are NOT done yet (good next tasks)
- **Multi-turn pushback** — let the user argue back at the mediator and get a revised synthesis. Would require maintaining conversation history and passing it back into a follow-up mediator call.
- **Bias history / Mem0 integration** — persist which biases appear across sessions so the app can say "you consistently show loss aversion." Mem0 Python SDK is the right tool.
- **Export to PDF** — one-page decision brief from the mediator output.
- **Custom bias library** — let users add their own domain-specific biases to the scanner prompt at runtime.
- **Streaming** — stream the mediator's response token-by-token using `client.messages.stream()` so the UI feels faster.
- **Deploy to Streamlit Cloud** — needs a `secrets.toml` or env var config for the API key; `st.secrets["ANTHROPIC_API_KEY"]` pattern.
