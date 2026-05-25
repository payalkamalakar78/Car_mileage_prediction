import pandas as pd
from sklearn.linear_model import LinearRegression
import pickle

# Load dataset
df = pd.read_csv("car_mileage_dataset.csv")

# Features and target
X = df[['engine', 'horsepower', 'weight']]
y = df['mileage']

# Train model
model = LinearRegression()
model.fit(X, y)

# Save model
pickle.dump(model, open('model.pkl', 'wb'))

print("Model trained successfully!")