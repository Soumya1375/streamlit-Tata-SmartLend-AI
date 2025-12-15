import os
from datetime import datetime
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import uuid

from sales_agent import recommend_loan
from verification_agent import verify_document
from underwriting_agent import underwriting_decision
from sanction_agent import sanction_decision

# ---------------------- MASTER AGENT ----------------------
def master_agent_workflow(applicant_name, monthly_income, loan_amount, loan_purpose,
                          doc_type, doc_number, dob,
                          cibil_score, employment_type, existing_loans):

    # Step 1: Sales Agent
    loan_result = recommend_loan(monthly_income, loan_amount, loan_purpose)
    loan_result["loan_amount"] = loan_amount

    # Step 2: Verification Agent
    kyc_result = verify_document(doc_type, doc_number.upper(), applicant_name, dob)

    # Step 3: Underwriting Agent
    # Calculate expected EMI from sales agent
    expected_emi = loan_result["estimated_emi"]
    underwriting_result = underwriting_decision(
        cibil_score,
        monthly_income,
        expected_emi,
        employment_type,
        existing_loans
    )

    # Step 4: Sanction Agent
    sanction = sanction_decision(
        underwriting_result,
        loan_result,
        applicant_name
    )

    # Step 5: Professional PDF (Master Report)
    pdf_path = generate_master_pdf(
        applicant_name,
        loan_result,
        kyc_result,
        underwriting_result,
        sanction
    )

    return {
        "loan_result": loan_result,
        "kyc_result": kyc_result,
        "underwriting_result": underwriting_result,
        "sanction": sanction,
        "pdf_path": pdf_path
    }

# ---------------------- MASTER PDF ----------------------
def generate_master_pdf(applicant_name, loan_result, kyc_result, underwriting_result, sanction):
    filename = f"Master_Loan_Report_{uuid.uuid4().hex[:8]}.pdf"
    filepath = os.path.join(os.getcwd(), filename)

    c = canvas.Canvas(filepath, pagesize=A4)
    width, height = A4

    # Header - Company Name
    c.setFont("Helvetica-Bold", 22)
    c.drawString(50, height - 50, "TATA CAPITAL LIMITED")

    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, height - 80, "Comprehensive Loan Approval Report")

    # Body
    y = height - 120
    c.setFont("Helvetica", 11)
    lines = [
        f"Report Date        : {datetime.now().strftime('%d-%m-%Y %H:%M')}",
        f"Applicant Name     : {applicant_name}",
        f"Loan Product       : {loan_result['recommended_product']}",
        f"Loan Amount        : ₹ {loan_result['loan_amount']}",
        f"Interest Rate      : {loan_result['interest_rate']}%",
        f"Tenure             : {loan_result['tenure_years']} Years",
        f"Estimated EMI      : ₹ {loan_result['estimated_emi']}",
        "",
        f"KYC Status         : {kyc_result['verification_status']} ({kyc_result['confidence']}%)",
        "",
        f"Underwriting Risk  : {underwriting_result['risk_level']}",
        f"Underwriting Score : {underwriting_result['risk_score']}",
        f"FOIR (%)           : {underwriting_result['foir']}",
        f"Decision Reasons   :",
    ]

    for reason in underwriting_result['reasons']:
        lines.append(f"   • {reason}")

    lines.append("")
    lines.append(f"Final Decision      : {sanction['final_decision']}")
    if sanction["pdf_path"]:
        lines.append(f"Sanction PDF        : {os.path.basename(sanction['pdf_path'])}")

    for line in lines:
        c.drawString(50, y, line)
        y -= 18
        if y < 80:  # avoid footer overlap
            c.showPage()
            y = height - 50

    # Footer
    c.drawString(50, 50, "Authorized Signatory – Tata Capital Limited")
    c.drawString(50, 35, "System Generated Report")

    c.save()
    return filepath
