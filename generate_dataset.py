import pandas as pd
import random

# Define possible values
genders = ["Male", "Female"]
married_status = ["Yes", "No"]
dependents = ["0", "1", "2", "3+"]
education = ["Graduate", "Not Graduate"]
self_employed = ["Yes", "No"]
property_area = ["Urban", "Semiurban", "Rural"]
loan_status = ["Y", "N"]

# Generate synthetic dataset
data = []
for i in range(1, 501):  # 500 rows
    row = {
        "Loan_ID": f"LP{i:06d}",
        "Gender": random.choice(genders),
        "Married": random.choice(married_status),
        "Dependents": random.choice(dependents),
        "Education": random.choice(education),
        "Self_Employed": random.choice(self_employed),
        "ApplicantIncome": random.randint(1500, 15000),
        "CoapplicantIncome": random.randint(0, 12000),
        "LoanAmount": random.randint(50, 350),
        "Loan_Amount_Term": random.choice([120, 180, 240, 300, 360]),
        "Credit_History": random.choice([0, 1]),
        "Property_Area": random.choice(property_area),
        "Loan_Status": random.choice(loan_status)
    }
    data.append(row)

# Save to CSV
df = pd.DataFrame(data)
df.to_csv("dataset/loan_data.csv", index=False)

print("✅ Synthetic dataset generated: dataset/loan_data.csv")
