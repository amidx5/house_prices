import numpy as np
from sklearn.linear_model import LinearRegression

model = LinearRegression()

# sizes = np.array([[50], [70], [90], [120]])
# prices = np.array([100000, 140000, 180000, 240000])

sizes = np.array([[50], [70], [90], [120]])
prices = np.array([100000, 140000, 180000, 240000])
test_sizes = np.array([[60], [100]])
test_prices = np.array([120000, 200000])


model.fit(sizes,prices)

print(model.predict([[100]]))

print(model.predict([[60]]))

size = float(input("Enter house size in square metres: "))
print(model.predict([[size]]))

# print(model.score(sizes, prices))

print(model.score(test_sizes, test_prices))
