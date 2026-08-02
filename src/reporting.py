import joblib
import pandas as pd
import xlsxwriter
import os

def generate_actuarial_report(model_path, X_test_raw, y_test, w_test, output_filename="Actuarial_Pricing_Report.xlsx"):
    """
    Generates a full audit-ready Excel report.
    """
    # 1. Load the model
    print(f"Loading model from {model_path}...")
    pipeline = joblib.load(model_path)
    
    # 2. Generate Predictions
    print("Generating predictions...")
    preds = pipeline.predict(X_test_raw)
    
    # 3. Build Audit View (Raw data + Predictions)
    df_report = X_test_raw.copy()
    df_report['Actual_Freq'] = y_test
    df_report['Predicted_Freq'] = preds
    df_report['Exposure'] = w_test
    df_report['Actual_Claims'] = y_test * w_test
    df_report['Expected_Claims'] = preds * w_test
    
    # 4. Lift Table
    df_report['decile'] = pd.qcut(preds, 10, labels=False) + 1
    lift_table = df_report.groupby('decile').agg({
        'Actual_Claims': 'sum',
        'Expected_Claims': 'sum'
    })
    lift_table['A_over_E'] = lift_table['Actual_Claims'] / lift_table['Expected_Claims']
    
    # 5. Save to reports folder
    os.makedirs("reports", exist_ok=True)
    full_path = os.path.join("reports", output_filename)
    
    print(f"Writing to {full_path}...")
    with pd.ExcelWriter(full_path, engine='xlsxwriter') as writer:
        df_report.to_excel(writer, sheet_name='Detailed_Audit_View', index=False)
        lift_table.to_excel(writer, sheet_name='Lift_Chart_Data')
        
        # Add Chart
        workbook = writer.book
        worksheet = writer.sheets['Lift_Chart_Data']
        chart = workbook.add_chart({'type': 'column'})
        chart.add_series({'values': '=Lift_Chart_Data!$D$2:$D$11', 'name': 'A/E Ratio'})
        worksheet.insert_chart('F2', chart)
        
    print("Report complete.")

if __name__ == "__main__":
    # --- THIS IS YOUR CONTROL PANEL ---
    # This only runs when you execute 'python src/reporting.py'
    # You can customize these variables here for a quick test run.
    
    # Example:
    # generate_actuarial_report(
    #     model_path='models/xgboost.pkl',
    #     X_test_raw=..., # You would need to load your data here too
    #     y_test=...,
    #     w_test=...
    # )
    print("This script is ready to generate reports. Import the function into your notebook or run via terminal.")