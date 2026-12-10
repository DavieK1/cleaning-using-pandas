import pandas as pd
import numpy as np
# Create a sample dirty dataset for analysis
raw_dirty_data = {
 'Student_ID':  [1, 2, 3, 4, 5],
 'Age': [21, -5, 22, 23, 20],
 'Grade': [88, 92, 92, None, 85]
}

df = pd.DataFrame(raw_dirty_data)
print("--- Before Cleaning Pipeline ---")
print(df)
# Step 1: Identify and drop exact matching duplicate rows
df = df.drop_duplicates()
# Step 2: Use logical conditions to turn impossible ages into a missing data placeholder
(np.nan)
df.loc[df['Age'] < 0, 'Age'] = np.nan
# Step 3: Handle the missing Grade value by imputing the column average (mean)
grade_average = df['Grade'].mean()
df['Grade'] = df['Grade'].fillna(grade_average)
# Step 4: Handle the remaining missing Age value by imputing the column middle value
#(median)
age_median = df['Age'].median()
df['Age'] = df['Age'].fillna(age_median)
print("\n--- After Cleaning Pipeline ---")
print(df)
