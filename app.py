
import streamlit as st
from pypdf import PdfReader
from io import BytesIO

st.set_page_config(
    page_title="Clinical Research Brain",
    page_icon="🧠"
)

st.title("🧠 Clinical Research Brain")
st.subheader("Clinical Research Document Assistant")

uploaded_file = st.file_uploader(
    "Upload a PDF document",
    type=["pdf"]
)

extracted_text = ""

if uploaded_file is not None:

    try:
        pdf = PdfReader(BytesIO(uploaded_file.getvalue()))

        st.success("PDF uploaded successfully!")

        st.write("Number of pages:", len(pdf.pages))

        for page in pdf.pages:
            extracted_text += page.extract_text() or ""

        if extracted_text.strip():

            st.subheader("Extracted Document Text")

            st.text_area(
                "PDF Content",
                extracted_text,
                height=300
            )

            st.download_button(
                "Download Extracted Text",
                extracted_text,
                file_name="extracted_text.txt"
            )

        else:
            st.warning("No readable text found in this PDF.")

    except Exception as e:
        st.error(f"PDF reading error: {e}")


# BASIC CLINICAL DOCUMENT QC

st.divider()

st.header("Clinical Document QC - Basic Checks")

if extracted_text.strip():

    required_terms = [
        "primary endpoint",
        "secondary endpoint",
        "inclusion criteria",
        "exclusion criteria",
        "sample size",
        "study duration"
    ]

    found_count = 0

    for term in required_terms:

        if term.lower() in extracted_text.lower():
            st.success(f"Found: {term}")
            found_count += 1

        else:
            st.warning(f"Not found: {term}")

    st.info(
        f"QC Summary: {found_count} of "
        f"{len(required_terms)} terms found."
    )

else:
    st.info("Please upload a PDF to start document QC.")
