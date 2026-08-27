import pandas as pd
from pathlib import Path
from predict import predict_batch


# Project root
BASE_DIR = Path(__file__).resolve().parents[1]

# Test CSV
test_file = BASE_DIR / "data" / "ids_dashboard_test.csv"


# Load test data
df = pd.read_csv(test_file)

print("Input shape:", df.shape)


# Run batch prediction
predictions = predict_batch(df)


print("\nPredictions:")

for prediction in predictions:
    print(prediction)