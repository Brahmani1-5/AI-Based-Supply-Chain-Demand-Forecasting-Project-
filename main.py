import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

np.random.seed(42)
month = np.random.randint(1, 13, 1000)
price = np.random.randint(100, 5000, 1000)
demand = 1000 - price * 0.5 + month * 50 + np.random.randint(-100, 100, 1000)

data = pd.DataFrame({'month': month, 'price': price, 'demand': demand})
X = data[['month', 'price']]
y = data['demand']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = LinearRegression()
model.fit(X_train, y_train)
pred = model.predict(X_test)
print("Error:", mean_absolute_error(y_test, pred))
print("Project Done - Supply Chain Demand Forecasting")
