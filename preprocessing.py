
from sklearn.preprocessing import MinMaxScaler

def preprocess_data(data):
    # Removing missing values to avoid incorrect model learning
    data = data.dropna()

    # I am scaling only 'Close' because it is my target focus
    scaler = MinMaxScaler()
    data['Close'] = scaler.fit_transform(data[['Close']])

    print("Preprocessing completed. Data normalized.")

    return data