import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle

print("Loading dataset...")

data = pd.read_csv("dataset.csv")

# Convert target column
data["Attrition"] = data["Attrition"].map({"Yes":1,"No":0})

# Convert text columns to numeric
data = pd.get_dummies(data)

# Split X and Y
X = data.drop("Attrition", axis=1)
y = data["Attrition"]

print("Training model...")

model = RandomForestClassifier()
model.fit(X, y)

# Save model
pickle.dump(model, open("model.pkl","wb"))

print("Model trained successfully")