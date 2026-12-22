import re
from extract_text import extract_text

def parse_invoice(text):
    data = {}
    m = re.search(r"Invoice No:\s*(\S+)", text)
    if m:
        data["invoice_no"] = m.group(1)
    m = re.search(r"Total Due:\s*\$([\d,]+)", text)
    if m:
        data["total"] = float(m.group(1).replace(",", ""))
    return data

def parse_receipt(text):
    data = {}
    m = re.search(r"Receipt No:\s*(\S+)", text)
    if m:
        data["receipt_no"] = m.group(1)
    m = re.search(r"Total Paid:\s*Rs\s*([\d,]+)", text)
    if m:
        data["total"] = float(m.group(1).replace(",", ""))
    return data

def parse_cv(text):
    data = {}
    m = re.search(r"[\w.]+@[\w.]+", text)
    if m:
        data["email"] = m.group(0)
    return data
def validate_total(items, total):
    s = sum(items)
    if s == total:
        return "OK: items add up to the total"
    return f"WARNING: items add up to {s}, but total says {total}"

if __name__ == "__main__":
    print(parse_invoice(extract_text("sample-invoice.pdf")))
    print(parse_receipt(extract_text("sample-receipt.pdf")))
    print(parse_cv(extract_text("sample-cv.pdf")))
    
    print(validate_total([300, 120], 420))
    print(validate_total([220, 180, 450], 850))