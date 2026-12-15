import pandas as pd

data = {
    'car_age': [2, 7, 5, 9, 3],
    'km_driven': [50000, 70000, 60000, 90000, 40000],
    'engine_cc': [1500, 2000, 1800, 2200, 1600],
    'price': [500000, 300000, 400000, 200000, 450000]
}

df = pd.DataFrame(data)