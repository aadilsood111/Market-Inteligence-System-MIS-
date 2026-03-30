import yfinance as yf

def load_stock_data(symbol="AAPL"):
    # I chose yfinance because it provides reliable historical stock data easily
    data = yf.download(symbol, start="2020-01-01", end="2024-01-01")
    
    # Basic check to ensure data is fetched properly
    print("Data loaded successfully with shape:", data.shape)
    
    return data