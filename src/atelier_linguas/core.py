"""Core: educational-project planning with an ethics readiness score.

The atelier plans *process* only. It contains no Indigenous vocabulary,
stories or cultural content: communities provide and approve any content,
and a sharing session is planned only when consent is granted.
Demo data is fictional and labelled.
"""
import math

FOCUS = ["listen", "create", "review", "share"]
FOCUS_LABEL = {
    "listen": "Listen & learn (with permission)",
    "create": "Create together",
    "review": "Community review",
    "reflect": "Reflect (no sharing without consent)",
    "share": "Share (consent granted)",
}


def demo_project():
    return {
        "fictional": True,
        "title": "Listening to Place Names (fictional example project)",
        "audience": "middle-school class (fictional)",
        "goal": "learn how communities name and care for places (fictional example)",
        "total_minutes": 240,
        "session_minutes": 60,
        "materials": ["paper maps (blank)", "colored pencils",
                      "audio recorder (only with permission)", "notebooks"],
        "community_partner": True,
        "consent": "granted",
        "attribution": True,
        "review_by_community": True,
    }


def readiness(project):
    """Ethics readiness 0-100 with explicit components and blockers."""
    parts = {
        "community_partner": 25 if project.get("community_partner") else 0,
        "consent": 25 if project.get("consent") == "granted" else 0,
        "attribution": 20 if project.get("attribution") else 0,
        "community_review": 20 if project.get("review_by_community") else 0,
        "materials": 10 if project.get("materials") else 0,
    }
    warnings = []
    if not project.get("community_partner"):
        warnings.append("no_partner")
    if project.get("consent") != "granted":
        warnings.append("consent_not_granted")
    if not project.get("attribution"):
        warnings.append("missing_attribution")
    if not project.get("review_by_community"):
        warnings.append("no_community_review")
    if not project.get("materials"):
        warnings.append("missing_materials")
    return sum(parts.values()), parts, warnings


def plan(project):
    if not isinstance(project, dict):
        raise ValueError("project must be a JSON object")
    total = project.get("total_minutes")
    per = project.get("session_minutes")
    if not isinstance(total, (int, float)) or total <= 0:
        raise ValueError("total_minutes must be positive")
    if not isinstance(per, (int, float)) or per <= 0:
        raise ValueError("session_minutes must be positive")
    if per > total:
        raise ValueError("session_minutes cannot exceed total_minutes")
    materials = project.get("materials") or []
    if not isinstance(materials, list) or not all(isinstance(m, str) for m in materials):
        raise ValueError("materials must be a list of strings")
    n_sessions = math.ceil(total / per)
    score, parts, warnings = readiness(project)
    consent = project.get("consent") == "granted"
    sessions = []
    remaining = total
    for i in range(n_sessions):
        minutes = min(per, remaining)
        remaining -= minutes
        focus = FOCUS[i % len(FOCUS)]
        if focus == "share" and not consent:
            focus = "reflect"  # never plan sharing without granted consent
        sessions.append({
            "number": i + 1,
            "focus": focus,
            "minutes": minutes,
            "materials": list(materials),
        })
    items = [{
        "title": f"Session {s['number']} — {FOCUS_LABEL[s['focus']]}",
        "meta": f"{s['minutes']} min · materials: {', '.join(s['materials']) or 'none listed'}",
        "badge": f"{s['minutes']} min",
    } for s in sessions]
    return {
        "agent": "ara1374",
        "fictional": True,
        "title": project.get("title", ""),
        "audience": project.get("audience", ""),
        "goal": project.get("goal", ""),
        "metrics": {
            "sessions": n_sessions,
            "readiness": score,
            "total_minutes": total,
            "materials": len(materials),
        },
        "items": items,
        "sessions": sessions,
        "readiness_parts": parts,
        "materials_checklist": [{"material": m, "ready": False} for m in materials],
        "warnings": ["fictional_data"] + warnings,
        "can_share": consent and bool(project.get("community_partner")),
    }


def chart_svg(project=None):
    """Deterministic SVG: ethics-readiness components of the demo project."""
    result = plan(project or demo_project())
    parts = result["readiness_parts"]
    maxima = {"community_partner": 25, "consent": 25, "attribution": 20,
              "community_review": 20, "materials": 10}
    rows = []
    for i, (key, value) in enumerate(parts.items()):
        y = 90 + i * 64
        width = int(value / maxima[key] * 520)
        label = key.replace("_", " ")
        rows.append(
            f'<text x="40" y="{y}" fill="#efc4a8" font-size="15">{label}</text>'
            f'<rect x="40" y="{y + 10}" width="{width}" height="26" rx="13" fill="#fb923c"/>'
            f'<text x="{52 + width}" y="{y + 29}" fill="#fff1e6" font-size="15" '
            f'font-weight="700">{value}/{maxima[key]}</text>')
    height = 130 + len(parts) * 64
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 {height}" '
            f'font-family="sans-serif"><rect width="760" height="{height}" rx="24" '
            f'fill="#1a0b06"/><text x="40" y="52" fill="#fff1e6" font-size="24" '
            f'font-weight="800">ARA 1374 — ethics readiness (fictional demo)</text>'
            + "".join(rows) + "</svg>\n")
