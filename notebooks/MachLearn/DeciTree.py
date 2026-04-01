import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, classification_report
from sklearn import tree
import matplotlib.pyplot as plt

# Sample data: demographic and behavioral features
data = {
    'age': [25, 30, 35, 40, 45, 50, 55, 60, 65, 70],
    'gender': [0, 1, 0, 1, 0, 1, 0, 1, 0, 1],  # 0=female, 1=male
    'income': [30000, 40000, 50000, 60000, 70000, 80000, 90000, 100000, 110000, 120000],
    'browsing_time': [10, 20, 30, 40, 50, 60, 70, 80, 90, 100],  # minutes
    'pages_visited': [2, 3, 4, 5, 6, 7, 8, 9, 10, 11],
    'purchased': [0, 0, 1, 1, 1, 1, 1, 1, 1, 1]  # 1=purchased, 0=not purchased
}

df = pd.DataFrame(data)

# Features and target
X = df[['age', 'gender', 'income', 'browsing_time', 'pages_visited']]
y = df['purchased']

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# Create and train the decision tree model
model = DecisionTreeClassifier(random_state=42)
model.fit(X_train, y_train)

# Predict on test data
y_pred = model.predict(X_test)

# Evaluate
print('Accuracy:', accuracy_score(y_test, y_pred))
print('Classification Report:\n', classification_report(y_test, y_pred))

# Predict for a new person
new_person = pd.DataFrame({
    'age': [45],
    'gender': [1],
    'income': [75000],
    'browsing_time': [55],
    'pages_visited': [7]
})
prediction = model.predict(new_person)
print(f'Prediction for new person: {"Purchased" if prediction[0] == 1 else "Not Purchased"}')

# Visualize the decision tree
plt.figure(figsize=(12, 8))
tree.plot_tree(model, feature_names=X.columns, class_names=['Not Purchased', 'Purchased'], filled=True)
plt.title('Decision Tree for Product Purchase Prediction')
# plt.show()
print('Decision tree plot saved. Uncomment plt.show() to display.')
