import sys
import os

# Add the project root directory to the python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.data_loader import load_dataset, EXPECTED_COLUMNS

def test_data_loader():
    print("Testing data loader...")
    try:
        df = load_dataset()
        
        # Verify shape
        assert len(df) > 0, "DataFrame is empty!"
        print(f"Success: Loaded DataFrame with {len(df):,} rows.")
        
        # Verify columns
        for col in EXPECTED_COLUMNS:
            assert col in df.columns, f"Missing expected column: {col}"
        print("Success: Checked that all expected columns are present.")
        
        # Verify date parsing
        import pandas as pd
        assert pd.api.types.is_datetime64_any_dtype(df['InvoiceDate']), "InvoiceDate was not parsed as datetime!"
        print("Success: Verified that 'InvoiceDate' column is parsed as datetime.")
        
        print("\n--- Summary of columns and types ---")
        print(df.dtypes)
        print("\nFirst few rows:")
        print(df.head(2))
        print("\nAll tests passed successfully!")
        
    except Exception as e:
        print(f"Test failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    test_data_loader()
