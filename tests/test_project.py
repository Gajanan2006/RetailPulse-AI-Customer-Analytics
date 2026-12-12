from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def test_dashboard_exists():
    assert (ROOT / "dashboard" / "app.py").exists()


def test_sales_dataset_exists():
    assert (ROOT / "data" / "sales_data.csv").exists()


def test_rfm_dataset_exists():
    assert (ROOT / "data" / "rfm_clusters.csv").exists()


def test_sales_dataset_columns():
    df = pd.read_csv(ROOT / "data" / "sales_data.csv")

    required_columns = [
        "Store_ID",
        "Product_ID",
        "Units_Sold",
        "Revenue"
    ]

    for column in required_columns:
        assert column in df.columns