import os
import logging
import pandas as pd
from typing import Optional, List

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Expected columns in the Online Retail II dataset
EXPECTED_COLUMNS = [
    "Invoice", 
    "StockCode", 
    "Description", 
    "Quantity", 
    "InvoiceDate", 
    "Price", 
    "Customer ID", 
    "Country"
]

def find_dataset_file(data_dir: str = "data") -> Optional[str]:
    """
    Search the data directory for the Online Retail II CSV file.
    
    Args:
        data_dir (str): Path to the directory containing datasets.
        
    Returns:
        Optional[str]: Path to the dataset file if found, else None.
    """
    if not os.path.exists(data_dir):
        logger.warning(f"Data directory '{data_dir}' does not exist.")
        return None
        
    # Check common names
    candidates = [
        "Copy of online_retail_II.csv",
        "online_retail_II.csv",
        "online_retail.csv"
    ]
    
    for filename in candidates:
        filepath = os.path.join(data_dir, filename)
        if os.path.isfile(filepath):
            logger.info(f"Dataset file found at: {filepath}")
            return filepath
            
    # Fallback to search for any CSV file containing 'retail'
    for file in os.listdir(data_dir):
        if file.endswith('.csv') and 'retail' in file.lower():
            filepath = os.path.join(data_dir, file)
            logger.info(f"Dataset file found via search: {filepath}")
            return filepath
            
    return None

def load_dataset(filepath: Optional[str] = None) -> pd.DataFrame:
    """
    Load the Online Retail dataset from a CSV file.
    
    Args:
        filepath (Optional[str]): Path to the CSV file. If None, it will search
                                  for a default dataset file under 'data/'.
                                  
    Returns:
        pd.DataFrame: Loaded pandas DataFrame.
        
    Raises:
        FileNotFoundError: If the dataset file is not found.
        ValueError: If expected columns are missing.
    """
    if filepath is None:
        filepath = find_dataset_file()
        if filepath is None:
            raise FileNotFoundError(
                "Dataset file not found. Please place your Online Retail II CSV file "
                "in the 'data/' directory (e.g., 'data/Copy of online_retail_II.csv')."
            )
            
    logger.info(f"Loading dataset from: {filepath} ...")
    
    # Define custom types for memory efficiency and safety
    # Customer ID is loaded as float/string to prevent issues with missing values (NaNs)
    # Price is float, Quantity is integer
    dtypes = {
        'Invoice': str,
        'StockCode': str,
        'Description': str,
        'Quantity': int,
        'Price': float,
        'Customer ID': float,
        'Country': str
    }
    
    try:
        # Load the dataset with automatic datetime parsing for 'InvoiceDate'
        df = pd.read_csv(
            filepath,
            dtype=dtypes,
            parse_dates=['InvoiceDate']
        )
        
        logger.info(f"Dataset loaded successfully with {len(df):,} rows and {len(df.columns)} columns.")
        
        # Validate columns
        validate_columns(df)
        
        # Log metadata summary
        log_dataframe_summary(df)
        
        return df
        
    except Exception as e:
        logger.error(f"Error loading dataset: {e}")
        raise

def validate_columns(df: pd.DataFrame) -> None:
    """
    Validate that the DataFrame contains all expected columns.
    
    Args:
        df (pd.DataFrame): The loaded DataFrame.
        
    Raises:
        ValueError: If any expected column is missing.
    """
    missing_cols = [col for col in EXPECTED_COLUMNS if col not in df.columns]
    if missing_cols:
        raise ValueError(
            f"The loaded dataset is missing required columns: {missing_cols}. "
            f"Expected columns: {EXPECTED_COLUMNS}"
        )
    logger.info("Dataset column validation passed.")

def log_dataframe_summary(df: pd.DataFrame) -> None:
    """
    Log basic summary statistics and metadata of the DataFrame.
    
    Args:
        df (pd.DataFrame): The DataFrame to summarize.
    """
    # Memory usage
    mem_usage = df.memory_usage(deep=True).sum() / (1024 * 1024)
    logger.info(f"DataFrame memory usage: {mem_usage:.2f} MB")
    
    # Missing values
    missing = df.isnull().sum()
    logger.info("Missing values count per column:")
    for col, count in missing.items():
        if count > 0:
            pct = (count / len(df)) * 100
            logger.info(f"  - {col}: {count:,} ({pct:.2f}%) missing")
        else:
            logger.info(f"  - {col}: 0 missing")
            
    # Date range
    if 'InvoiceDate' in df.columns:
        min_date = df['InvoiceDate'].min()
        max_date = df['InvoiceDate'].max()
        logger.info(f"Data Date Range: {min_date} to {max_date}")

if __name__ == "__main__":
    # Test loading
    try:
        df = load_dataset()
        print("\n--- First 5 rows of loaded dataset ---")
        print(df.head())
    except Exception as e:
        print(f"Failed to load dataset: {e}")
