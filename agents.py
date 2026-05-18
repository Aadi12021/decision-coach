import json
import anthropic
from concurrent.futures import ThreadPoolExecutor

client = anthropic.Anthropic()
MODEL = "claude-sonnet-4-6"


def run_system1(decision_text: str) -> dict:
    prompt = f"""You are System 1 — the fast, intuitive, emotional decision-making process from Kahneman & Tversky's dual-process theory.

Analyze this decision from a gut-feeling, instinctive perspective. Trust emotions, patterns, and immediate reactions.

Decision: {decision_text}

Return ONLY a JSON object with these exact keys:
{{
  "gut_feeling": "one sentence describing the immediate gut reaction",
  "emotional_response": "the primary emotion this decision evokes and why",
  "instinctive_recommendation": "go / don't go / wait",
  "confidence": "high / medium / low",
  "key_drivers": ["driver 1", "driver 2", "driver 3"]
}}
No markdown, no preamble, no explanation outside the JSON."""

    response = client.messages.create(
        model=MODEL,
        max_tokens=1024,
        messages=[{"role": "user", "content": prompt}],
    )
    return json.loads(response.content[0].text)


def run_system2(decision_text: str) -> dict:
    prompt = f"""You are System 2 — the slow, deliberate, analytical decision-making process from Kahneman & Tversky's dual-process theory.

Analyze this decision systematically. Consider evidence, probabilities, trade-offs, and long-term consequences.

Decision: {decision_text}

Return ONLY a JSON object with these exact keys:
{{
  "analysis": "2-3 sentence systematic analysis of the decision",
  "pros": ["pro 1", "pro 2", "pro 3"],
  "cons": ["con 1", "con 2", "con 3"],
  "analytical_recommendation": "go / don't go / wait",
  "confidence": "high / medium / low",
  "key_considerations": ["consideration 1", "consideration 2", "consideration 3"]
}}
No markdown, no preamble, no explanation outside the JSON."""

    response = client.messages.create(
        model=MODEL,
        max_tokens=1024,
        messages=[{"role": "user", "content": prompt}],
    )
    return json.loads(response.content[0].text)


def run_bias_scanner(system1: dict, system2: dict) -> dict:
    prompt = f"""You are a cognitive bias detection expert trained in Kahneman & Tversky's research.

Analyze the following System 1 (intuitive) and System 2 (analytical) outputs for cognitive biases.

System 1 Output:
{json.dumps(system1, indent=2)}

System 2 Output:
{json.dumps(system2, indent=2)}

Identify the top 3-5 cognitive biases present. For each bias, indicate which system it appears in.

Return ONLY a JSON object with these exact keys:
{{
  "biases": [
    {{
      "name": "bias name",
      "system": "System 1 / System 2 / Both",
      "description": "how this bias is manifesting in the analysis",
      "severity": "high / medium / low"
    }}
  ],
  "overall_risk": "high / medium / low",
  "risk_summary": "1-2 sentence summary of the overall bias risk in this decision"
}}
No markdown, no preamble, no explanation outside the JSON."""

    response = client.messages.create(
        model=MODEL,
        max_tokens=1024,
        messages=[{"role": "user", "content": prompt}],
    )
    return json.loads(response.content[0].text)


def run_mediator(system1: dict, system2: dict, biases: dict) -> dict:
    prompt = f"""You are a wise decision-making mediator who synthesizes intuitive and analytical perspectives.

You have been given System 1 (intuitive), System 2 (analytical), and identified cognitive biases. Find the truth between intuition and analysis, acknowledge what each gets right, and give a nuanced final recommendation.

System 1 Output:
{json.dumps(system1, indent=2)}

System 2 Output:
{json.dumps(system2, indent=2)}

Bias Analysis:
{json.dumps(biases, indent=2)}

Return ONLY a JSON object with these exact keys:
{{
  "key_tension": "the core tension between what gut and analysis are saying",
  "what_intuition_gets_right": "what System 1 is correctly picking up on",
  "what_analysis_gets_right": "what System 2 is correctly identifying",
  "blind_spots": ["blind spot 1", "blind spot 2"],
  "recommendation": "clear, nuanced final recommendation in 2-3 sentences",
  "watch_out_for": ["watch out 1", "watch out 2"],
  "confidence": "high / medium / low"
}}
No markdown, no preamble, no explanation outside the JSON."""

    response = client.messages.create(
        model=MODEL,
        max_tokens=1024,
        messages=[{"role": "user", "content": prompt}],
    )
    return json.loads(response.content[0].text)


def analyze_decision(decision_text: str) -> dict:
    with ThreadPoolExecutor(max_workers=2) as executor:
        future_s1 = executor.submit(run_system1, decision_text)
        future_s2 = executor.submit(run_system2, decision_text)
        system1 = future_s1.result()
        system2 = future_s2.result()

    biases = run_bias_scanner(system1, system2)
    mediator = run_mediator(system1, system2, biases)

    return {
        "system1": system1,
        "system2": system2,
        "biases": biases,
        "mediator": mediator,
    }
