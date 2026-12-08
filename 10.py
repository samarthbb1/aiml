import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

x = np.array([1, 2, 3, 4, 5, 6, 7, 8]).reshape(-1, 1)
y = np.array([2, 4, 5, 4, 6, 7, 8, 9])

model = LinearRegression()
model.fit(x, y)

pred = model.predict(x)

print("Intercept:", round(model.intercept_, 4))
print("Slope:", round(model.coef_[0], 4))
print("R^2:", round(model.score(x, y), 4))

plt.scatter(x, y, label="Data points")
plt.plot(x, pred, label="Regression line")
plt.xlabel("X")
plt.ylabel("Y")
plt.title("Simple Linear Regression")
plt.legend()
plt.show()