from openpyxl import Workbook

def export_to_excel(rows, filename="result.xlsx"):
    wb = Workbook()
    ws = wb.active
    ws.append(["Document", "Number", "Date", "Total", "Currency"])
    for row in rows:
        ws.append(row)
    wb.save(filename)
    return filename