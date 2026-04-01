import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# Load dataset
csv_path = "../../data/raw/daily-bike-share.csv" 
df = pd.read_csv(csv_path)

# Use numeric features only; drop the date string column
feature_columns = [
    'instant',
    'season',
    'yr',
    'mnth',
    'holiday',
    'weekday',
    'workingday',
    'weathersit',
    'temp',
    'atemp',
    'hum',
    'windspeed',
]

X = df[feature_columns]
y = df['rentals']

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train linear regression model
model = LinearRegression()
model.fit(X_train, y_train)

# Predict and evaluate
y_pred = model.predict(X_test)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))
r2 = r2_score(y_test, y_pred)

print(f"Linear Regression RMSE: {rmse:.2f}")
print(f"Linear Regression R^2: {r2:.4f}")

# Example prediction for the first test sample
example_features = X_test.iloc[[0]]
example_pred = model.predict(example_features)
print("\nExample input:")
print(example_features.to_dict(orient='records')[0])
print(f"Predicted rentals: {example_pred[0]:.0f}")
print(f"Actual rentals: {y_test.iloc[0]}")
 