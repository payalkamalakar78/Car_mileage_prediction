import pandas as pd
import random

# Number of records
num_records = 3000

# Empty list to store data
data = []

# Generate records
for i in range(num_records):

    engine = random.randint(800, 3000)
    horsepower = random.randint(50, 250)
    weight = random.randint(700, 2500)

    # Mileage calculation
    mileage = 35 - (engine * 0.005) - (horsepower * 0.03) - (weight * 0.002)

    # Add random variation
    mileage = mileage + random.uniform(-2, 2)

    # Avoid negative mileage
    if mileage < 5:
        mileage = 5

    # Round mileage
    mileage = round(mileage, 2)

    # Add row to dataset
    data.append([
        engine,
        horsepower,
        weight,
        mileage
    ])

# Create DataFrame
df = pd.DataFrame(data, columns=[
    'engine',
    'horsepower',
    'weight',
    'mileage'
])

# Save CSV file
df.to_csv('car_mileage_dataset.csv', index=False)

print("3000 records generated successfully!")
print(df.head())