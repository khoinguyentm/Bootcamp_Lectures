import pandas as pd  
import numpy as np  

# Set seed for reproducibility  
np.random.seed(42)  

# Generate sample data  
n = 1000
data = {  
    "ID": range(1, n + 1),  
    "Age": np.random.randint(18, 60, size=n),  
    "Income": np.random.normal(50000, 15000, size=n).astype(int),  
    "Department": np.random.choice(["HR", "Sales", "IT", "Marketing"], size=n),  
    "Satisfaction_Score": np.random.randint(1, 6, size=n),  # 1 to 5 scale  
}  

df = pd.DataFrame(data)  

# 1. Mean and median age  
mean_age = df["Age"].mean()  
median_age = df["Age"].median()  

# 2. Standard deviation of income  
std_income = df["Income"].std()  

# 3. Most common department  
most_common_dept = df["Department"].mode()[0] 

# 4. Average satisfaction score per department  
avg_satisfaction_per_dept = df.groupby("Department")["Satisfaction_Score"].mean()  

# 5. Age of the person with the highest income  
age_highest_income = df.loc[df["Income"].idxmax(), "Age"]  

# 6. Number of employees earning more than $60,000  
high_income_count = (df["Income"] > 60000).sum()  

# 7. Income range (max - min)  
income_range = df["Income"].max() - df["Income"].min()  

# 8. Number of employees with a satisfaction score of 5  
high_satisfaction_count = (df["Satisfaction_Score"] == 5).sum()  

# 9. Oldest person's age and their department  
oldest_person = df.loc[df["Age"].idxmax(), ["Age", "Department"]]  

# 10. Correlation between Age and Income  
age_income_corr = df["Age"].corr(df["Income"])  

# Print results  
print(f"1. Mean Age: {mean_age}, Median Age: {median_age}")  
print(f"2. Standard Deviation of Income: {std_income}")  
print(f"3. Most Common Department: {most_common_dept}")  
print("4. Average Satisfaction Score per Department:")  
print(avg_satisfaction_per_dept)  
print(f"5. Age of the person with highest income: {age_highest_income}")  
print(f"6. Number of employees earning more than $60,000: {high_income_count}")  
print(f"7. Income Range: {income_range}")  
print(f"8. Number of employees with a satisfaction score of 5: {high_satisfaction_count}")  
print(f"9. Oldest Person - Age: {oldest_person['Age']}, Department: {oldest_person['Department']}")  
print(f"10. Correlation between Age and Income: {age_income_corr}")  
