def create_features(data):
    # Adding Moving Average to capture short-term trends
    data['MA_10'] = data['Close'].rolling(window=10).mean()

    # Lag feature helps model understand previous day dependency
    data['Lag_1'] = data['Close'].shift(1)

    # Extra feature (my addition to improve model performance)
    data['EMA_10'] = data['Close'].ewm(span=10).mean()

    data = data.dropna()

    print("Feature engineering completed. New features added.")

    return data