from typing import Dict, List


def generate_explanation(result: Dict) -> Dict:
    """
    Generate human-readable explanation for an AI likelihood score.

    Args:
        result: Output from inference_engine.run_inference()

    Returns:
        {
            "summary": str,
            "reasons": List[str],
            "risk_label": str,
            "final_score": float,
        }
    """
    score = result.get("final_score", 0.0)
    risk = result.get("risk_label", "MINIMAL")
    fv = result.get("feature_vector", {})

    text = fv.get("text_features", {})
    code = fv.get("code_features", {})
    behavior = fv.get("behavioral_features", {})

    reasons: List[str] = []

    # ── Text-based reasons ──────────────────────────────────────────────────
    if text.get("word_count", 0) > 30:
        reasons.append("Commit message is unusually long and detailed (common in AI-generated commits).")

    if text.get("starts_capital", 0):
        reasons.append("Commit message starts with a capital letter (AI tends to write polished messages).")

    if text.get("type_token_ratio", 0) > 0.85:
        reasons.append("Commit message shows very high lexical diversity (AI vocabulary breadth).")

    # ── Code-based reasons ───────────────────────────────────────────────────
    if code.get("has_docstring", 0):
        reasons.append("Code contains docstrings, which AI tools consistently generate.")

    if code.get("comment_ratio", 0) > 0.3:
        reasons.append(f"High comment ratio ({code['comment_ratio']:.0%}) — AI often over-comments code.")

    if code.get("entropy", 0) > 4.5:
        reasons.append("High code entropy suggests complex, structured code typical of AI generation.")

    # ── Behavioral reasons ───────────────────────────────────────────────────
    if behavior.get("burst_ratio", 0) > 0.5:
        reasons.append("High burst activity detected — many commits in quick succession.")

    if behavior.get("night_commit_ratio", 0) > 0.6:
        reasons.append("Majority of commits made during unusual hours (late night / early morning).")

    if not reasons:
        reasons.append("No strong AI indicators detected. Contribution appears human-like.")

    # ── Summary ──────────────────────────────────────────────────────────────
    if risk == "HIGH":
        summary = f"⚠️  HIGH likelihood ({score:.0%}) of AI-generated contribution."
    elif risk == "MEDIUM":
        summary = f"🔶 MEDIUM likelihood ({score:.0%}) of AI-generated contribution."
    elif risk == "LOW":
        summary = f"🟡 LOW likelihood ({score:.0%}) of AI involvement detected."
    else:
        summary = f"✅ Contribution appears human-generated (score: {score:.0%})."

    return {
        "summary": summary,
        "reasons": reasons,
        "risk_label": risk,
        "final_score": score,
    }
