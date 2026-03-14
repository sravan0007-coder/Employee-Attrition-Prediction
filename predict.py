import pandas as pd
import pickle

# Load dataset
data = pd.read_csv("dataset.csv")

# Convert Attrition
data["Attrition"] = data["Attrition"].map({"Yes":1,"No":0})

# Convert categorical columns
data = pd.get_dummies(data)

# Load trained model
model = pickle.load(open("model.pkl","rb"))

# Take first employee record
X = data.drop("Attrition", axis=1)
sample = X.iloc[0:1]

prediction = model.predict(sample)

if prediction[0] == 1:
    print("Employee may leave the company")
else:
    print("Employee will stay in the company")
    