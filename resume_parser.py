
from PyPDF2 import PdfReader
from io import BytesIO
from PIL import Image
import pytesseract
import fitz

# Tesseract location
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)


def extract_resume_text(uploaded_file):

    file_name = uploaded_file.name.lower()

    # PDF file processing
    if file_name.endswith(".pdf"):

        pdf_data = BytesIO(uploaded_file.getvalue())

        reader = PdfReader(pdf_data)

        text = ""

        for page in reader.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

        # If PDF has selectable text, return it
        if len(text.strip()) > 50:
            return text

        # Otherwise use OCR for scanned PDF
        pdf_document = fitz.open(
            stream=uploaded_file.getvalue(),
            filetype="pdf"
        )

        ocr_text = ""

        for page in pdf_document:
            pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))

            image = Image.frombytes(
                "RGB",
                [pix.width, pix.height],
                pix.samples
            )

            ocr_text += pytesseract.image_to_string(image) + "\n"

        pdf_document.close()

        return ocr_text

    # JPG and PNG processing
    elif file_name.endswith((".jpg", ".jpeg", ".png")):

        image = Image.open(
            BytesIO(uploaded_file.getvalue())
        )

        return pytesseract.image_to_string(image)

    else:
        return ""

