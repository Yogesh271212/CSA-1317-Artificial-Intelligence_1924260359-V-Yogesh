# P30: Basic Linear Regression for Predicting a Continuous Variable

import numpy as np
from sklearn.linear_model import LinearRegression

# Sample dataset: Hours Studied (X) vs Exam Score (y)
X = np.array([[1], [2], [3], [4], [5], [6], [7], [8]])
y = np.array([35, 42, 50, 58, 65, 72, 80, 88])

# Create and train the Linear Regression model
model = LinearRegression()
model.fit(X, y)

# Display learned parameters
print(f"Slope (Coefficient): {model.coef_[0]:.2f}")
print(f"Intercept: {model.intercept_:.2f}")

# Predict score for new study hours
test_hours = np.array([[5.5], [9.0]])
predictions = model.predict(test_hours)

for hours, pred in zip(test_hours.flatten(), predictions):
    print(f"Predicted score for {hours} hours studied: {pred:.2f}")
