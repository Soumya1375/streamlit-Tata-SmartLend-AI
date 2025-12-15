def verify_document(doc_type, doc_number, name, dob):
    """
    Multi-Document Verification Agent
    Supported docs:
    - PAN
    - Aadhaar
    - Voter ID
    - Passport
    - Driving Licence
    """

    doc_type = doc_type.lower()

    valid = False
    confidence = 0

    # ---------- PAN ----------
    if doc_type == "pan":
        valid = (
            len(doc_number) == 10 and
            doc_number[:5].isalpha() and
            doc_number[5:9].isdigit() and
            doc_number[9].isalpha()
        )
        confidence = 90 if valid else 35

    # ---------- Aadhaar ----------
    elif doc_type == "aadhaar":
        valid = doc_number.isdigit() and len(doc_number) == 12
        confidence = 88 if valid else 30

    # ---------- Voter ID ----------
    elif doc_type == "voter id":
        valid = len(doc_number) in [10, 11]
        confidence = 85 if valid else 30

    # ---------- Passport ----------
    elif doc_type == "passport":
        valid = len(doc_number) == 8 and doc_number[0].isalpha()
        confidence = 92 if valid else 40

    # ---------- Driving Licence ----------
    elif doc_type == "driving licence":
        valid = len(doc_number) >= 10
        confidence = 80 if valid else 30

    # ---------- Name & DOB check ----------
    name_valid = len(name.strip()) >= 3
    dob_valid = len(dob.strip()) >= 8

    if valid and name_valid and dob_valid:
        status = "VERIFIED"
    elif valid:
        status = "PARTIALLY VERIFIED"
        confidence -= 15
    else:
        status = "REJECTED"

    return {
        "document_type": doc_type.upper(),
        "verification_status": status,
        "confidence": confidence
    }
