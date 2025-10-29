from flask import Flask, render_template
import pandas as pd

app = Flask(__name__)

@app.route('/')
def invoice():
    try:
        # Load and clean Excel
        df = pd.read_excel('Priyaaa.xlsx')
        df.columns = df.columns.str.strip().str.replace('\n', ' ', regex=False)

        # Debug print: list columns
        print("\n🔍 Excel Columns:")
        for col in df.columns:
            print(repr(col))

        # Required columns (check if they exist)
        required_cols = [
            'PKT', 'Qty in Units', 'Gross Value', 'CGST Amount',
            'Base Value', 'MRP / Pack', 'Batch No.', 'Var / Pack Desc.', 'Pack Code / (CAT)'
        ]

        for col in required_cols:
            if col not in df.columns:
                print(f"⚠️ [WARNING] Missing column: {col}")

        # Extract values and compute
        pkt = df.get('PKT', pd.Series([0] * len(df)))
        qty = df.get('Qty in Units', pd.Series([0] * len(df)))
        df['Good Qty'] = pkt * qty

        df['Ref Doc Net Amt'] = df.get('Gross Value', pd.Series([0] * len(df)))
        df['SGST / UGST Amt'] = df.get('CGST Amount', pd.Series([0] * len(df)))  # Same as CGST
        df['CGST Amount'] = df.get('CGST Amount', pd.Series([0] * len(df)))
        df['Ref Doc Gross'] = df.get('Base Value', pd.Series([0] * len(df)))
        df['MRP'] = df.get('MRP / Pack', pd.Series([''] * len(df)))
        df['Batch Code'] = df.get('Batch No.', pd.Series([''] * len(df)))
        df['Material Desc'] = df.get('Var / Pack Desc.', pd.Series([''] * len(df)))
        df['Material'] = df.get('Pack Code / (CAT)', pd.Series([''] * len(df))).astype(str).str.replace('\n', '', regex=False).str.strip()

        # Final columns
        final_cols = [
            'Material', 'Material Desc', 'Batch Code', 'MRP',
            'Good Qty', 'Ref Doc Gross', 'CGST Amount',
            'SGST / UGST Amt', 'Ref Doc Net Amt'
        ]

        final_df = df[final_cols]
        data = final_df.to_dict(orient='records')

        print("\n✅ Sample Data:")
        if data:
            print(data[0])
        else:
            print("❌ No data found")

        return render_template('upload_form.html', data=data)

    except Exception as e:
        return f"❌ Error processing Excel file: {e}"

if __name__ == '__main__':
    app.run(debug=True)
