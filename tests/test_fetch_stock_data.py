from src.data.fetch_stock_data import fetch_stock_data

def test_fetch_stock_data():
    df = fetch_stock_data("AAPL", "2020-01-01", "2020-02-01")
    assert not df.empty, "DataFrame should not be empty"
    assert "Close" in df.columns, "Data should contain 'Close' column"
