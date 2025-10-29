import pdfplumber
import pandas as pd

def extract_pdf_invoice_data(pdf_path):
    data = []

    with pdfplumber.open(pdf_path) as pdf:
        gst_invoice_no = ""
        sap_invoice_no = ""
        invoice_date = ""

        for page in pdf.pages:
            text = page.extract_text()

            # Extract top section details once
            if not gst_invoice_no:
                for line in text.split('\n'):
                    if "GST INVOICE NO" in line:
                        gst_invoice_no = line.split(":")[-1].strip()
                    if "SAP REFERENCE NO" in line:
                        sap_invoice_no = line.split(":")[-1].strip()
                    if "INVOICE DT" in line or "INVOICE DATE" in line:
                        invoice_date = line.split(":")[-1].strip()

            # Table extraction
            table = page.extract_table()
            if not table or len(table[0]) < 15:
                continue

            for row in table[1:]:
                try:
                    material = row[1]
                    material_desc = row[2]
                    batch_code = row[4]
                    mrp = row[5]

                    # Good Qty = Qty in Units × No. of PKT / Unit
                    qty_units = float(row[7]) if row[7] else 0
                    pkt_per_unit = float(row[6]) if row[6] else 0
                    good_qty = qty_units * pkt_per_unit

                    ref_doc_gross = row[10]
                    sgst_amt = row[13]
                    cgst_amt = row[14]
                    ref_doc_net_amt = row[15]

                    row_data = {
                        "Invoice No": sap_invoice_no,
                        "GST INVOICE NO": gst_invoice_no,
                        "Material": material,
                        "Material Desc": material_desc,
                        "Batch Code": batch_code,
                        "MRP": mrp,
                        "Good Qty": good_qty,
                        "Ref Doc Gross": ref_doc_gross,
                        "CGST Amount": cgst_amt,
                        "SGST / UGST Amt": sgst_amt,
                        "Ref Doc Net Amt": ref_doc_net_amt,
                        "GR Date": invoice_date,
                        "Invoice Date": invoice_date
                    }
                    data.append(row_data)
                except Exception as e:
                    print("Row skipped due to error:", e)

    return pd.DataFrame(data)

# === Usage ===
pdf_path = "DE2530328104.pdf"  # Replace with actual path
output_path = "invoice_output.xlsx"

df = extract_pdf_invoice_data(pdf_path)
df.to_excel(output_path, index=False)

print("✅ Excel created:", output_path)
