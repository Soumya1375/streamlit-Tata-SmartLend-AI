def recommend_loan(monthly_income, loan_amount, purpose):

    eligibility_ratio = loan_amount / (monthly_income * 12)

    if purpose.lower() == "education":
        product = "Education Loan"
        interest = 9.5
    elif purpose.lower() == "home":
        product = "Home Loan"
        interest = 8.5
    elif purpose.lower() == "business":
        product = "Business Loan"
        interest = 11.5
    else:
        product = "Personal Loan"
        interest = 13.5

    if eligibility_ratio <= 0.3:
        risk = "LOW"
    elif eligibility_ratio <= 0.5:
        risk = "MEDIUM"
    else:
        risk = "HIGH"

    tenure_years = 5
    total_interest = loan_amount * interest * tenure_years / 100
    total_payable = loan_amount + total_interest
    emi = int(total_payable / (tenure_years * 12))

    return {
        "recommended_product": product,
        "interest_rate": interest,
        "risk_category": risk,
        "estimated_emi": emi,
        "tenure_years": tenure_years
    }

