from app.fraud.schemas import Decision


def calculate_decision(risk_score: int) -> Decision:
    if risk_score >= 70:
        return Decision.BLOCKED
    if risk_score >= 40:
        return Decision.REVIEW
    return Decision.APPROVED