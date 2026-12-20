import streamlit as st
import pymupdf
from pathlib import Path
from src.text_chunker import chunk_text

BASE_DIR = Path(__file__).resolve().parent
LOGO_PATH = BASE_DIR / "assets" / "zero_logo.png"
ICON_PATH = BASE_DIR / "assets" / "zero_icon.png"

st.set_page_config(
    page_title="ZERO AI",
    page_icon=str(ICON_PATH),
    layout="wide"
)

st.image(
    str(LOGO_PATH),
    width=200
)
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

    extracted_text = ""

    for page in pdf_document:
        extracted_text += page.get_text()


    pdf_document.close()

    #display results

    st.subheader("📄 Extracted Document Text")

    if extracted_text.strip():

        chunks = chunk_text(extracted_text, chunk_size=500, overlap=50)

        st.subheader("📄 Text Chunking")

        st.success(
            f"Text has been chunked into {len(chunks)} chunks."
        )

        for index, chunk in enumerate(chunks):
            with st.expander(f"Chunk {index + 1}"):
                st.write(chunk)


        st.text_area(
            "Document Content:",
            extracted_text,
            height=400
        )

    else:
        st.warning(
            "No reloadable text found.",
            "This PDF may contain scanned images."
        )
    


