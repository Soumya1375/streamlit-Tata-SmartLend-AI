from datetime import datetime
import uuid
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import os


def generate_sanction_letter(data):
    """
    Generates Loan Sanction PDF
    """

    filename = f"Sanction_Letter_{data['sanction_id']}.pdf"
    filepath = os.path.join(os.getcwd(), filename)

    c = canvas.Canvas(filepath, pagesize=A4)
    width, height = A4

    # Header
    c.setFont("Helvetica-Bold", 18)
    c.drawString(50, height - 50, "Tata Capital Limited")

    c.setFont("Helvetica", 12)
    c.drawString(50, height - 80, "Loan Sanction Letter")

    # Body
    y = height - 130
    c.setFont("Helvetica", 11)

    content = [
        f"Sanction ID       : {data['sanction_id']}",
        f"Applicant Name   : {data['applicant_name']}",
        f"Loan Product     : {data['loan_product']}",
        f"Sanction Amount  : ₹ {data['loan_amount']}",
        f"Interest Rate    : {data['interest_rate']} %",
        f"Tenure           : {data['tenure']} Years",
        f"Monthly EMI      : ₹ {data['emi']}",
        f"Risk Category    : {data['risk_level']}",
        f"Final Decision   : {data['final_decision']}",
        f"Sanction Date    : {data['date']}"
    ]

    for line in content:
        c.drawString(50, y, line)
        y -= 22

    y -= 20
    c.drawString(50, y, "This sanction is subject to standard terms and conditions.")
    y -= 20
    c.drawString(50, y, "This is a system-generated document.")

    # Footer
    c.drawString(50, 60, "Authorized Signatory")
    c.drawString(50, 40, "Tata Capital")

    c.save()
    return filepath


def sanction_decision(underwriting_result, loan_result, applicant_name):
    """
    FINAL Sanction Agent
    """

    sanction_id = str(uuid.uuid4())[:8].upper()

    if underwriting_result["decision"] == "APPROVED":
        final_decision = "SANCTIONED"
    elif underwriting_result["decision"] == "REVIEW":
        final_decision = "MANUAL REVIEW REQUIRED"
    else:
        final_decision = "REJECTED"

    data = {
        "sanction_id": sanction_id,
        "applicant_name": applicant_name,
        "loan_product": loan_result["recommended_product"],
        "loan_amount": loan_result["loan_amount"],
        "interest_rate": loan_result["interest_rate"],
        "tenure": loan_result["tenure_years"],
        "emi": loan_result["estimated_emi"],
        "risk_level": underwriting_result["risk_level"],
        "final_decision": final_decision,
        "date": datetime.now().strftime("%d-%m-%Y")
    }

    pdf_path = None
    if final_decision == "SANCTIONED":
        pdf_path = generate_sanction_letter(data)

    return {
        "sanction_id": sanction_id,
        "final_decision": final_decision,
        "pdf_path": pdf_path
    }
