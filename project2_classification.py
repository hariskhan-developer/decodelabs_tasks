# Task 2: Data Classification using Decision Tree
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, classification_report

# 1. Dummy Data Taiyar Karna (Age, EstimatedSalary, Purchased)
data = {
    'Age': [22, 25, 47, 52, 46, 56, 27, 32, 25, 44, 39, 40, 59, 35, 28],
    'EstimatedSalary': [20000, 35000, 150000, 90000, 28000, 133000, 54000, 120000, 50000, 75000, 61000, 80000, 140000, 58000, 43000],
    'Purchased': [0, 0, 1, 1, 0, 1, 0, 1, 0, 0, 0, 1, 1, 0, 0]
}

df = pd.DataFrame(data)
print("--- original Data Sample ---")
print(df.head())

# 2. Features (X) aur Target (y) ko alag karna
X = df[['Age', 'EstimatedSalary']]
y = df['Purchased']

# 3. Data ko Train aur Test sets mein split karna
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 4. Decision Tree Classifier Model banana aur train karna
model = DecisionTreeClassifier(random_state=42)
model.fit(X_train, y_train)

# 5. Predictions lena
y_pred = model.predict(X_test)

# 6. Model ki accuracy check karna
accuracy = accuracy_score(y_test, y_pred)
print(f"\nModel Accuracy: {accuracy * 100:.2f}%")
print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# 7. New Customer ke liye Prediction karna (Age: 45, Salary: 95000)
new_customer = [[45, 95000]]
prediction = model.predict(new_customer)
status = "Khareedega (Will Buy)" if prediction[0] == 1 else "Nahi Khareedega (Will Not Buy)"
print(f"\nNew Customer (Age 45, Salary 95k) Prediction: {status}")
