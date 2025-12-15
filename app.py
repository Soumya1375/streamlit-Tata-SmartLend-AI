import streamlit as st
import sys
import os

# ================= PATH SETUP =================
AGENTS_PATH = os.path.join(os.path.dirname(__file__), "agents")
sys.path.append(AGENTS_PATH)

# ================= IMPORT AGENTS =================
from sales_agent import recommend_loan
from verification_agent import verify_document
from underwriting_agent import underwriting_decision
from master_agent import master_agent_workflow

# ================= PAGE CONFIG =================
st.set_page_config(
    page_title="Tata SmartLend – Master Agent AI",
    layout="centered"
)

st.title("🏦 Tata SmartLend – Agentic AI Loan Platform")
st.caption("End-to-end AI agents handling sales, verification, underwriting, and sanctioning")

# ================= SESSION STATE =================
if "master_result" not in st.session_state:
    st.session_state.master_result = None

# ================= TABS =================
tab1, tab2, tab3, tab4 = st.tabs(
    ["🧾 Sales Agent", "🪪 Verification Agent", "📊 Underwriting Agent", "🤖 Master Agent"]
)

# ================= SALES AGENT TAB =================
with tab1:
    st.subheader("📋 Loan Recommendation (Sales Agent)")

    income = st.number_input("Monthly Income (₹)", 10000, 300000, 50000, key="sales_income")
    loan_amount = st.number_input("Required Loan Amount (₹)", 50000, 5000000, 500000, key="sales_loan_amount")
    purpose = st.selectbox("Loan Purpose", ["Personal", "Home", "Education", "Business"], key="sales_purpose")

    if st.button("🔍 Get Loan Recommendation", key="sales_btn"):
        result = recommend_loan(income, loan_amount, purpose)
        result["loan_amount"] = loan_amount
        st.session_state.master_result = None  # reset Master Agent

        st.success("✅ Loan Recommendation Generated")
        st.metric("Product", result["recommended_product"])
        st.metric("Interest Rate (%)", result["interest_rate"])
        st.metric("Risk Category", result["risk_category"])
        st.metric("Estimated EMI (₹)", result["estimated_emi"])
        st.metric("Tenure (Years)", result["tenure_years"])

# ================= VERIFICATION AGENT TAB =================
with tab2:
    st.subheader("🪪 KYC Verification – Multi-document")

    doc_type = st.selectbox("Document Type", ["PAN", "Aadhaar", "Voter ID", "Passport", "Driving Licence"], key="kyc_doc")
    doc_number = st.text_input("Document Number", key="kyc_number")
    name = st.text_input("Full Name", key="kyc_name")
    dob = st.text_input("Date of Birth (DD-MM-YYYY)", key="kyc_dob")

    if st.button("🔐 Verify Document", key="kyc_btn"):
        result = verify_document(doc_type, doc_number.upper(), name, dob)
        st.session_state.master_result = None  # reset Master Agent

        if result["verification_status"] == "VERIFIED":
            st.success(f"✅ VERIFIED ({result['confidence']}%)")
        elif result["verification_status"] == "PARTIALLY VERIFIED":
            st.warning(f"⚠️ PARTIAL ({result['confidence']}%)")
        else:
            st.error(f"❌ REJECTED ({result['confidence']}%)")

# ================= UNDERWRITING AGENT TAB =================
with tab3:
    st.subheader("📊 Credit Underwriting")

    cibil = st.number_input("CIBIL Score", 300, 900, 750, key="uw_cibil")
    uw_income = st.number_input("Monthly Income (₹)", 10000, 300000, 50000, key="uw_income")
    expected_emi = st.number_input("Expected EMI (₹)", 1000, 100000, 15000, key="uw_emi")
    employment = st.selectbox("Employment Type", ["Salaried", "Self-Employed"], key="uw_employment")
    loans = st.selectbox("Existing Loans", ["None", "Home Loan", "Personal Loan", "Multiple Loans"], key="uw_loans")

    if st.button("📈 Run Underwriting", key="uw_btn"):
        result = underwriting_decision(cibil, uw_income, expected_emi, employment, loans)
        st.session_state.master_result = None  # reset Master Agent

        if result["decision"] == "APPROVED":
            st.success("✅ APPROVED")
        elif result["decision"] == "REVIEW":
            st.warning("⚠️ REVIEW REQUIRED")
        else:
            st.error("❌ REJECTED")

        st.metric("Risk Level", result["risk_level"])
        st.metric("FOIR (%)", result["foir"])
        st.metric("Risk Score", result["risk_score"])

        st.write("### Decision Reasons")
        for r in result["reasons"]:
            st.write("•", r)

# ================= MASTER AGENT TAB =================
with tab4:
    st.subheader("🤖 Master Agent – Complete Loan Processing")

    applicant_name = st.text_input("Applicant Name", key="master_name")
    monthly_income = st.number_input("Monthly Income (₹)", 10000, 300000, 50000, key="master_income")
    loan_amount = st.number_input("Loan Amount (₹)", 50000, 5000000, 500000, key="master_loan")
    loan_purpose = st.selectbox("Loan Purpose", ["Personal", "Home", "Education", "Business"], key="master_purpose")
    doc_type = st.selectbox("Document Type", ["PAN", "Aadhaar", "Voter ID", "Passport", "Driving Licence"], key="master_doc_type")
    doc_number = st.text_input("Document Number", key="master_doc_number")
    dob = st.text_input("Date of Birth (DD-MM-YYYY)", key="master_dob")
    cibil_score = st.number_input("CIBIL Score", 300, 900, 750, key="master_cibil")
    employment_type = st.selectbox("Employment Type", ["Salaried", "Self-Employed"], key="master_employment")
    existing_loans = st.selectbox("Existing Loans", ["None", "Home Loan", "Personal Loan", "Multiple Loans"], key="master_loans")

    if st.button("🏁 Run Master Agent", key="master_btn"):
        result = master_agent_workflow(
            applicant_name, monthly_income, loan_amount, loan_purpose,
            doc_type, doc_number, dob,
            cibil_score, employment_type, existing_loans
        )

        st.session_state.master_result = result

        # Display summary
        st.write("### 🧾 Final Sanction Decision")
        st.success(f"Status: {result['sanction']['final_decision']}")
        st.write("Sanction ID:", result['sanction']['sanction_id'])

        if result['pdf_path']:
            with open(result['pdf_path'], "rb") as pdf:
                st.download_button(
                    label="📥 Download Master PDF Report",
                    data=pdf,
                    file_name=os.path.basename(result['pdf_path']),
                    mime="application/pdf"
                )

