import pandas as pd

file1 = "file1.xlsx"
file2 = "file2.xlsx"

sheet1 = 0  
sheet2 = 0

column1 = "Column_Name" 
column2 = "Column_Name"  

output_file = "common_values.xlsx"

df1 = pd.read_excel(file1, sheet_name=sheet1)
df2 = pd.read_excel(file2, sheet_name=sheet2)

set1 = set(df1[column1].dropna().astype(str))
set2 = set(df2[column2].dropna().astype(str))

common_values = sorted(set1.intersection(set2))

output_df = pd.DataFrame(common_values, columns=["Common_Values"])
output_df.to_excel(output_file, index=False)

print(f"Found {len(common_values)} common values. Saved to {output_file}")
