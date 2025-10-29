import pandas as pd

def process_all_sheets(file_path):
    all_sheets = pd.read_excel(file_path, sheet_name=None)
    final_records = []

    for sheet_name, df in all_sheets.items():
        df.columns = df.columns.str.strip().str.replace('\n', ' ', regex=False)

        # Rename columns for uniform access
        rename_map = {
            'No. of PKT / Unit': 'PKT',
            'Qty in Units': 'Qty',
            'Gross Value': 'Ref Doc Net Amt',
            'CGST Amount': 'CGST Amount',
            'Base Value': 'Ref Doc Gross',
            'MRP / Pack': 'MRP',
            'Batch No.': 'Batch Code',
            'Var / Pack Desc.': 'Material Desc',
            'Pack Code / (CAT)': 'Material',
            'Invoice Date': 'Invoice Date'
        }
        df.rename(columns=rename_map, inplace=True)

        # Ensure required columns exist
        for col in ['PKT', 'Qty']:
            if col not in df.columns:
                df[col] = 0

        # Safely convert numeric fields
        df['PKT'] = pd.to_numeric(df['PKT'], errors='coerce').fillna(0)
        df['Qty'] = pd.to_numeric(df['Qty'], errors='coerce').fillna(0)

        # Calculate Good Qty
        df['Good Qty'] = df['PKT'] * df['Qty']

        # Fill in other mapped columns (with defaults if not present)
        df['Ref Doc Net Amt'] = pd.to_numeric(df.get('Ref Doc Net Amt', 0), errors='coerce').fillna(0)
        df['SGST / UGST Amt'] = pd.to_numeric(df.get('CGST Amount', 0), errors='coerce').fillna(0)
        df['CGST Amount'] = pd.to_numeric(df.get('CGST Amount', 0), errors='coerce').fillna(0)
        df['Ref Doc Gross'] = pd.to_numeric(df.get('Ref Doc Gross', 0), errors='coerce').fillna(0)
        df['MRP'] = df.get('MRP', '')
        df['Batch Code'] = df.get('Batch Code', '')
        df['Material Desc'] = df.get('Material Desc', '')

        # Extract numeric Material Code from text
        df['Material'] = df.get('Material', '').astype(str)
        df['Material'] = df['Material'].str.extract(r'^(\d+)')
        df = df[df['Material'].notna()]

        # Add Invoice fields as blank
        df['Invoice No'] = ''
        df['GST INVOICE NO'] = ''
        df['GR Date'] = df.get('Invoice Date', '')
        df['Invoice Date'] = df.get('Invoice Date', '')

        # Final column order
        final_cols = [
            'Invoice No', 'GST INVOICE NO', 'Material', 'Material Desc', 'Batch Code', 'MRP',
            'Good Qty', 'Ref Doc Gross', 'CGST Amount',
            'SGST / UGST Amt', 'Ref Doc Net Amt', 'GR Date', 'Invoice Date'
        ]

        cleaned_df = df[final_cols]
        final_records.extend(cleaned_df.to_dict(orient='records'))

    return final_records
