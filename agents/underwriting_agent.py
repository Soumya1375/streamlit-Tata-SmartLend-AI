def underwriting_decision(
    cibil_score,
    monthly_income,
    requested_emi,
    employment_type,
    existing_loans
):
    """
    PRO Underwriting Agent
    Makes loan approval decision using multi-factor risk analysis
    """

    reasons = []
    risk_score = 0

    # -------- CIBIL SCORE --------
    if cibil_score >= 750:
        risk_score += 1
        reasons.append("Excellent credit history")
    elif cibil_score >= 650:
        risk_score += 2
        reasons.append("Average credit history")
    else:
        risk_score += 4
        reasons.append("Poor credit history")

    # -------- FOIR (EMI / Income) --------
    foir = requested_emi / monthly_income

    if foir <= 0.35:
        risk_score += 1
        reasons.append("Healthy income-to-EMI ratio")
    elif foir <= 0.5:
        risk_score += 2
        reasons.append("Moderate repayment burden")
    else:
        risk_score += 4
        reasons.append("High repayment burden")

    # -------- Employment Type --------
    if employment_type == "Salaried":
        risk_score += 1
        reasons.append("Stable salaried employment")
    else:
        risk_score += 2
        reasons.append("Variable self-employed income")

    # -------- Existing Loans --------
    if existing_loans == "None":
        risk_score += 1
        reasons.append("No existing loan liabilities")
    else:
        risk_score += 3
        reasons.append("Existing loan obligations")

    # -------- FINAL DECISION --------
    if risk_score <= 6:
        decision = "APPROVED"
        risk_level = "LOW"
    elif risk_score <= 10:
        decision = "REVIEW"
        risk_level = "MEDIUM"
    else:
        decision = "REJECTED"
        risk_level = "HIGH"

    return {
        "decision": decision,
        "risk_level": risk_level,
        "foir": round(foir * 100, 2),
        "risk_score": risk_score,
        "reasons": reasons
    }
