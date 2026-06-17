import pandas as pd

# Read CSV file
df = pd.read_csv("students.csv")

# Display first and last rows
print("First 5 Rows:")
print(df.head())

print("\nLast 5 Rows:")
print(df.tail())

# Display data types
print("\nData Types:")
print(df.dtypes)

# Summary statistics
print("\nSummary Statistics:")
print(df.describe())

# Filter students with marks greater than 85
filtered_df = df[df["Marks"] > 85]

print("\nStudents with Marks > 85:")
print(filtered_df)

# Save filtered data
filtered_df.to_csv("filtered_students.csv", index=False)

print("\nFiltered data saved as filtered_students.csv")