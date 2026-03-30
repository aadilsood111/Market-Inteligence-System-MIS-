import matplotlib.pyplot as plt

from src.data_loader import load_stock_data
from src.preprocessing import preprocess_data
from src.features import create_features
from src.split_data import split_data
from src.model import train_baseline_model
from src.evaluation import evaluate_model

# STEP 1: Load Data
data = load_stock_data()

# STEP 2: Preprocess
data = preprocess_data(data)

# STEP 3: Feature Engineering
data = create_features(data)

# STEP 4: Split Data
X_train, X_test, y_train, y_test = split_data(data)

# STEP 5: Train Model
model = train_baseline_model(X_train, y_train)

# STEP 6: Evaluate
predictions, rmse = evaluate_model(model, X_test, y_test)

# Visualization (added by me for better understanding)
plt.plot(y_test.values, label="Actual Prices")
plt.plot(predictions, label="Predicted Prices")
plt.legend()
plt.title("Stock Price Prediction (Baseline Model)")
plt.show()
