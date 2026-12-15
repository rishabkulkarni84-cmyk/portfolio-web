from joblib import dump
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

from car_data import df


X = df[['car_age', 'km_driven', 'engine_cc']]
y = df['price']

X_train, X_test, y_train, y_test = train_test_split( X,y,test_size=0.2,random_state=42)

model = LinearRegression()
model.fit(X_train, y_train)
dump(model, 'car_price_model.joblib')

print(f"Training score: {model.score(X_train, y_train):.2f}")
print(f"Test score: {model.score(X_test, y_test):.2f}")
