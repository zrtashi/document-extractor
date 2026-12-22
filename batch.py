from extract_text import extract_text
from parse_fields import parse_invoice, parse_receipt, parse_cv
from export_excel import export_to_excel

def process(files):
    rows = []
    for name in files:
        text = extract_text(name)
        if "INVOICE" in text:
            d = parse_invoice(text)
            rows.append(["Invoice", d.get("invoice_no"), d.get("total")])
        elif "RECEIPT" in text:
            d = parse_receipt(text)
            rows.append(["Receipt", d.get("receipt_no"), d.get("total")])
        else:
            d = parse_cv(text)
            rows.append(["CV", d.get("email"), ""])
    return rows

if __name__ == "__main__":
    files = ["sample-invoice.pdf", "sample-receipt.pdf", "sample-cv.pdf"]
    rows = process(files)
    for r in rows:
        print(r)
    print(export_to_excel(rows))