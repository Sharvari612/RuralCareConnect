import pandas as pd
from sklearn.tree import DecisionTreeClassifier

# Load dataset
data = pd.read_csv("symptoms.csv")

# Features
X = data[['Fever', 'Cough', 'Headache', 'Fatigue']]

# Target
y = data['Disease']

# Train model
model = DecisionTreeClassifier()
model.fit(X, y)

# Save model if needed
print("Model trained successfully!")

test_data = pd.DataFrame(
    [[1, 1, 0, 1]],
    columns=['Fever', 'Cough', 'Headache', 'Fatigue']
)

#test prediction
prediction = model.predict(test_data)

print(prediction[0])