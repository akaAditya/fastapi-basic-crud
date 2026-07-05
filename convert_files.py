import os
import pandas as pd
from docx2pdf import convert as docx_to_pdf_convert
from pdf2docx import Converter as PDFToDocxConverter

# ==========================================
# 📊 1. EXCEL TO CSV
# ==========================================
def excel_to_csv(excel_file_path, output_csv_path):
    try:
        print(f"⏳ Converting Excel to CSV: {excel_file_path}")
        # Pandas DataFrame mein read kiya aur CSV mein dump kar diya
        df = pd.read_excel(excel_file_path)
        df.to_csv(output_csv_path, index=False)
        print(f"✅ Success! CSV saved at: {output_csv_path}\n")
    except Exception as e:
        print(f"❌ Error in Excel to CSV: {e}\n")


# ==========================================
# 📈 2. CSV TO EXCEL
# ==========================================
def csv_to_excel(csv_file_path, output_excel_path):
    try:
        print(f"⏳ Converting CSV to Excel: {csv_file_path}")
        # CSV ko read karke openpyxl engine se Excel banaya
        df = pd.read_csv(csv_file_path)
        df.to_excel(output_excel_path, index=False, engine='openpyxl')
        print(f"✅ Success! Excel saved at: {output_excel_path}\n")
    except Exception as e:
        print(f"❌ Error in CSV to Excel: {e}\n")


# ==========================================
# 📄 3. DOCX TO PDF
# ==========================================
def docx_to_pdf(docx_file_path, output_pdf_path):
    try:
        print(f"⏳ Converting DOCX to PDF: {docx_file_path}")
        # docx2pdf automatically Microsoft Word ke background process ko use karta hai
        docx_to_pdf_convert(docx_file_path, output_pdf_path)
        print(f"✅ Success! PDF saved at: {output_pdf_path}\n")
    except Exception as e:
        print(f"❌ Error in DOCX to PDF: {e}\n")


# ==========================================
# 📕 4. PDF TO DOCX
# ==========================================
def pdf_to_docx(pdf_file_path, output_docx_path):
    try:
        print(f"⏳ Converting PDF to DOCX: {pdf_file_path}")
        # pdf2docx driver ko use karke saare pages convert karenge
        cv = PDFToDocxConverter(pdf_file_path)
        cv.convert(output_docx_path, start=0, end=None) # start=0, end=None matlab saare pages
        cv.close()
        print(f"✅ Success! DOCX saved at: {output_docx_path}\n")
    except Exception as e:
        print(f"❌ Error in PDF to DOCX: {e}\n")


# ==========================================
# 🚀 MAIN EXECUTION BLOCK FOR TESTING
# ==========================================
if __name__ == "__main__":
    print("--- 🛠️ File Converter Automation Started 🛠️ ---\n")
    
    # [IMPORTANT]: Apne system ke files ke mutabik in paths ko change kar lena bhai!
    
    # Test 1: Excel to CSV
    # excel_to_csv("students_data.xlsx", "converted_students.csv")
    
    # Test 2: CSV to Excel
    # csv_to_excel("converted_students.csv", "new_students_backup.xlsx")
    
    # Test 3: DOCX to PDF
    # docx_to_pdf("my_resume.docx", "my_resume.pdf")
    
    # Test 4: PDF to DOCX
    # pdf_to_docx("my_resume.pdf", "editable_resume.docx")