def split_data(data):
    # I used time-based split because stock data is sequential
    X = data[['MA_10', 'Lag_1', 'EMA_10']]
    y = data['Close']

    split_index = int(len(data) * 0.8)

    X_train, X_test = X[:split_index], X[split_index:]
    y_train, y_test = y[:split_index], y[split_index:]

    print("Data split into training and testing sets.")

    return X_train, X_test, y_train, y_test