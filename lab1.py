import pandas as pd
import math

# Step 1: Read from ages.txt
try:
    with open('ages.txt', 'r') as file:
        age_data = file.read()
except FileNotFoundError:
    print("The file ages.txt was not found.")
    exit()

# Step 2: Ask how many numbers to read
n = int(input("Enter n:  "))

# Step 2 Convert text into a list of floats
ages_str_list = age_data.strip().split(',')
ages = []

if len(ages_str_list) < n:
    print(f"The file has only {len(ages_str_list)} numbers. Reading all available.")
    n = len(ages_str_list)

# Read first n numbers
for i in range(n):
    try:
        num = float(ages_str_list[i].strip())
        ages.append(num)
    except ValueError:
        print(f"Invalid number: {ages_str_list[i]}")

# Step 3: Round ages DOWN to nearest integer
ages = [math.floor(a) for a in ages]
print("Rounded ages:", ages)

# Step 4: Read scores.csv into dictionary
try:
    df = pd.read_csv('scores.csv')
except FileNotFoundError:
    print("The file scores.csv was not found.")
    exit()

# Step 5: Convert to dictionary
dic = df.to_dict(orient='list')

# Step 6: Add ages as new column
while len(ages) < len(dic['Name']):
    ages.append(None)  # Fill missing ages with None

dic['ages'] = ages  # Add new column to dictionary

# Step 7: Convert dictionary to DataFrame and print
df = pd.DataFrame(dic)
print("\nData Frame:")
print(df)

# Step 8: Find max age
max_age = df['ages'].max()
print("\nMaximum age:", max_age)

# Step 9: Append new row (Daniel,10,78)
new_row = {'Name': 'Daniel', 'ages': 10, 'Score': 78.0}
df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
print("\nAfter adding Daniel:")
print(df)

# Step 10: Deduct p from Ben’s score (second row)
p = float(input("Enter deduction p: "))
df.loc[1, 'Score'] -= p  # Row 1 is Ben

# Step 11: Round score to upper half-point
def round_half_up(score):
    return math.ceil(score * 2) / 2

df['Score'] = df['Score'].apply(round_half_up)
print("\nAfter rounding Score column:")
print(df)

# Step 12: Mean and Median
mean_score = df['Score'].mean()
median_score = df['Score'].median()
print(f"\nMean score: {mean_score}")
print(f"Median score: {median_score}")

# Step 13: Filter ages between 12 and 15
df_filtered = df[(df['ages'] >= 12) & (df['ages'] <= 15)]
print("\nFiltered DataFrame (ages between 12 and 15):")
print(df_filtered)

# Step 14: Mean and Median of filtered scores
if not df_filtered.empty:
    mean_f = df_filtered['Score'].mean()
    median_f = df_filtered['Score'].median()
    print(f"\nFiltered Mean Score: {mean_f}")
    print(f"Filtered Median Score: {median_f}")
else:
    print("No data in the filtered range.")
