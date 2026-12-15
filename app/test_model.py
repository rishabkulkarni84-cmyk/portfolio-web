
import joblib
import pandas as pd

model = joblib.load("model.pkl")

data = pd.DataFrame({
    "area": [1500],
    "bedrooms": [3],
    "age": [5]
})

price = model.predict(data)[0]

print("Predicted Price:", price)

assert price > 0

print("Model test passed")
