import streamlit as st
import fitz
import pandas as pd
from ai_extract import ai_extract
from export_excel import export_to_excel

st.set_page_config(page_title="Document Extractor", page_icon="📄", layout="centered")

st.markdown("""
<style>
    .main-title {
        background: linear-gradient(90deg, #1e3a8a, #2563eb);
        color: white;
        padding: 24px;
        border-radius: 12px;
        text-align: center;
        margin-bottom: 8px;
    }
    .main-title h1 { color: white; margin: 0; font-size: 32px; }
    .main-title p { color: #dbeafe; margin: 6px 0 0 0; font-size: 15px; }
    .stDownloadButton button {
        background-color: #2563eb;
        color: white;
        border-radius: 8px;
        padding: 10px 24px;
        font-weight: bold;
    }
</style>
<div class="main-title">
    <h1>📄 Document Extractor</h1>
    <p>Upload invoice, receipt or CV PDFs and get clean, structured data in seconds.</p>
</div>
""", unsafe_allow_html=True)

st.write("")
uploaded_files = st.file_uploader("Choose PDF files", type="pdf", accept_multiple_files=True)

rows = []
if uploaded_files:
    for uploaded_file in uploaded_files:
        try:
            doc = fitz.open(stream=uploaded_file.read(), filetype="pdf")
            text = ""
            for page in doc:
                text += page.get_text()
        except Exception:
            st.warning(f"{uploaded_file.name} could not be read. It may be password-protected.")
            continue
        try:
            data = ai_extract(text)
        except Exception:
            st.error("Could not reach the AI service. Please check your internet and try again.")
            continue
        rows.append({
            "Document": data.get("document_type"),
            "Number": data.get("number"),
            "Date": data.get("date"),
            "Total": data.get("total"),
            "Currency": data.get("currency"),
        })

if rows:
    st.success(f"{len(rows)} document(s) processed")
    df = pd.DataFrame(rows)
    st.dataframe(df, width="stretch")
    excel_rows = [[r["Document"], r["Number"], r["Date"], r["Total"], r["Currency"]] for r in rows]
    export_to_excel(excel_rows, "result.xlsx")
    with open("result.xlsx", "rb") as f:
        st.download_button("⬇ Download Excel", f, file_name="result.xlsx")

st.divider()
st.caption("Built with Python, Streamlit and Gemini AI · PDF files only")