
from io import BytesIO

import fitz
from docx import Document
import pymupdf


MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB


def extract_resume_text(uploaded_file):
    """
    Extract readable text from an uploaded PDF or DOCX resume.
    """

    file_name = uploaded_file.name.lower()

    if not file_name.endswith((".pdf", ".docx")):
        raise ValueError("Please upload a PDF or DOCX file.")

    file_bytes = uploaded_file.getvalue()

    if not file_bytes:
        raise ValueError("The uploaded file is empty.")

    if len(file_bytes) > MAX_FILE_SIZE:
        raise ValueError("File size must be 10 MB or less.")

    extracted_text = ""

    # PDF extraction
    if file_name.endswith(".pdf"):
        with fitz.open(
            stream=file_bytes,
            filetype="pdf"
        ) as pdf:

            if pdf.needs_pass:
                raise ValueError(
                    "This PDF is password-protected."
                )

            for page in pdf:
                extracted_text += page.get_text("text") + "\n"

    # DOCX extraction
    elif file_name.endswith(".docx"):
        document = Document(BytesIO(file_bytes))

        # Extract normal paragraphs
        paragraphs = [
            paragraph.text
            for paragraph in document.paragraphs
            if paragraph.text.strip()
        ]

        # Extract text from tables
        table_text = []

        for table in document.tables:
            for row in table.rows:
                cells = [
                    cell.text.strip()
                    for cell in row.cells
                    if cell.text.strip()
                ]

                if cells:
                    table_text.append(" | ".join(cells))

        extracted_text = "\n".join(
            paragraphs + table_text
        )

    # Clean up extra blank lines
    extracted_text = "\n".join(
        line.strip()
        for line in extracted_text.splitlines()
        if line.strip()
    )

    if not extracted_text.strip():
        raise ValueError(
            "No readable text found. "
            "The PDF may be scanned or image-based. "
            "OCR support is not included yet."
        )

    return extracted_text
