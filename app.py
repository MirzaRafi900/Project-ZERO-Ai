import streamlit as st
import pymupdf

st.set_page_config(
    page_title= "ZERO AI",
    page_icon= "🤖",
    layout= "wide"
)

st.title("🤖 ZERO")
st.subheader("Zenith Engine for Retrieval and organization")

st.write(
    "An intelligent academic research assistant"
    "powered by Natural Language Processing and RAG"
)

st.divider()

uploaded_file = st.file_uploader(
    "📄 Upload your PDF file here",
    type=["pdf"],
)

if uploaded_file is not None:
    st.success("PDF uploaded succeessfully!")
    st.write("Filename:", uploaded_file.name)

    # Open the uploaded pdf file using PyMuPDF

    pdf_document = pymupdf.open(
        stream=uploaded_file.getvalue(),
        filetype="pdf"
    )

    #Extract tect from all pages of the pdf file

    extract-text = ""

    for page in pdf_document:
        extracted_text += page.get_text()

    pdf_document.close()

    #display results

    st.subheader("📄 Extracted Document Text")

    if extracted_text.strip():
        st.text_are(
            "Document Content:",
            extracted_text,
            height=400
        )

    else:
        st.warning(
            "No reloadable text found.",
            "This PDF may contain scanned images."
        )
    


