import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
import pickle

# Load dataset
df = pd.read_csv("dataset/loan_data.csv")

# Forward fill missing values
df.ffill(inplace=True)

# Encode categorical variables
le = LabelEncoder()
for col in ['Gender','Married','Education','Self_Employed','Property_Area','Dependents']:
    df[col] = le.fit_transform(df[col])

# Convert Loan_Status (Y/N) to 1/0
df['Loan_Status'] = df['Loan_Status'].map({'Y':1, 'N':0})

# Drop Loan_ID (not useful for prediction)
df = df.drop('Loan_ID', axis=1)

# Features and target
X = df.drop('Loan_Status', axis=1)
y = df['Loan_Status']

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

# Save model
pickle.dump(model, open("loan_model.pkl", "wb"))
print("✅ Model trained and saved as loan_model.pkl")
