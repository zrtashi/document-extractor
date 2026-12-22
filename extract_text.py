import pymupdf as fitz

def extract_text(pdf_path):
    doc = fitz.open(pdf_path)
    text = ""
    for page in doc:
        text += page.get_text()
    return text

if __name__ == "__main__":
    for name in ["sample-invoice.pdf", "sample-receipt.pdf", "sample-cv.pdf"]:
        print("=" * 40)
        print(name)
        print("=" * 40)
        print(extract_text(name))