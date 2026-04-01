import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# Sample data: years of experience and corresponding salaries
years_experience = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]).reshape(-1, 1)
salaries = np.array([30000, 35000, 40000, 45000, 50000, 55000, 60000, 65000, 70000, 75000])

# Create and train the linear regression model
model = LinearRegression()
model.fit(years_experience, salaries)

# Predict salaries for the training data
predicted_salaries = model.predict(years_experience)

# Plot the data and the regression line
plt.scatter(years_experience, salaries, color='blue', label='Actual Salaries')
plt.plot(years_experience, predicted_salaries, color='red', label='Predicted Salaries')
plt.xlabel('Years of Experience')
plt.ylabel('Salary')
plt.title('Linear Regression: Salary vs Years of Experience')
plt.legend()
# plt.show()

# Predict salary for a new employee with 16 years of experience
new_experience = np.array([[16]])
predicted_salary = model.predict(new_experience)
print(f"Predicted salary for 16 years of experience: ${predicted_salary[0]:.2f}")

# Print the model coefficients
print(f"Intercept: {model.intercept_}")
print(f"Coefficient: {model.coef_[0]}")
