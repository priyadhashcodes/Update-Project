import pandas as pd

def process_excel(file_path):
    df = pd.read_excel(file_path)
    df.columns = df.columns.str.strip().str.replace('\n', ' ', regex=False)

    # Compute Good Qty
    pkt = df.get('PKT', pd.Series([0] * len(df)))
    qty = df.get('Qty in Units', pd.Series([0] * len(df)))
    df['Good Qty'] = pkt * qty

    # Set required columns
    df['Ref Doc Net Amt'] = df.get('Gross Value', pd.Series([0] * len(df)))
    df['SGST / UGST Amt'] = df.get('CGST Amount', pd.Series([0] * len(df)))
    df['CGST Amount'] = df.get('CGST Amount', pd.Series([0] * len(df)))
    df['Ref Doc Gross'] = df.get('Base Value', pd.Series([0] * len(df)))
    df['MRP'] = df.get('MRP / Pack', pd.Series([''] * len(df)))
    df['Batch Code'] = df.get('Batch No.', pd.Series([''] * len(df)))
    df['Material Desc'] = df.get('Var / Pack Desc.', pd.Series([''] * len(df)))
    '''df['Material'] = df.get('Pack Code / (CAT)', pd.Series([''] * len(df))).astype(str).str.replace('\n', '', regex=False).str.strip()

    # Filter: remove rows with Material having unwanted trailing characters like '(B)' or ')'
    df = df[~df['Material'].str.contains(r'\(.*\)', na=False)]  # removes rows with (B), (A), etc.


    # Clean and strip whitespace/newlines
    df['Material'] = df.get('Pack Code / (CAT)', pd.Series([''] * len(df))).astype(str).str.replace('\n', '',
                                                                                                    regex=True).str.strip()

    # Filter out rows where Material is just 'B)', 'A)', etc. — full row is unwanted
    df = df[~df['Material'].str.fullmatch(r'[A-Z]\)', na=True)]

    # Optional: If 'nan' is being read as a string, also remove such rows
    df = df[df['Material'].str.lower() != 'nan']
'''
    # Get the column and clean it
#   df['Material'] = df.get('Pack Code / (CAT)', pd.Series([''] * len(df))).astype(str)

    # Extract only the numeric part from the beginning of the string
    #df['Material'] = df['Material'].str.extract(r'(\d+)')  # Extract only digits'''


    # Drop rows where Material is NaN (i.e., no valid number found)


    df['Material'] = df.get('Pack Code / (CAT)', pd.Series([''] * len(df))).astype(str)

    # Extract only digits from the beginning of the string before any parentheses or non-digit characters
    df['Material'] = df['Material'].str.extract(r'^(\d+)')
    df = df[df['Material'].notna()]

    # Add empty columns for output
    df['Invoice No'] = ''
    df['GST INVOICE NO'] = ''
    df['GR Date'] = ''
    df['Invoice Date'] = ''

    # Final column order
    final_cols = [
        'Invoice No', 'GST INVOICE NO', 'Material', 'Material Desc', 'Batch Code', 'MRP',
        'Good Qty', 'Ref Doc Gross', 'CGST Amount',
        'SGST / UGST Amt', 'Ref Doc Net Amt', 'GR Date', 'Invoice Date'
    ]

    final_df = df[final_cols]
    return final_df.to_dict(orient='records')
