#1
import pandas as pd

df = pd.read_csv("demo.csv")
print(df)

# products.csv file banavva mate
products_csv = """ID,Name,Price
P01,Laptop,50000
P02,Mouse,800
P03,Keyboard,1500
P04,Monitor,12000
"""

with open("products.csv", "w", encoding="utf-8") as file:
    file.write(products_csv)

# Read products.csv
df = pd.read_csv("products.csv")

# Display first 2 rows and shape
print("First 2 rows:")
print(df.head(2))

print("\nDimensions (rows, columns):", df.shape)

#2
import pandas as pd

df = pd.read_csv("products.csv")

# Filter rows where Price > 5000
filtered_products = df[df["Price"] > 5000]

print("Products with Price greater than 5000:")
print(filtered_products)

#3
import pandas as pd

# marks.csv file banavva mate
marks_csv = """Student,English,Maths
Rahul,85,90
Priya,92,95
Amit,78,80
Anjali,88,95
"""

with open("marks.csv", "w", encoding="utf-8") as file:
    file.write(marks_csv)

# Read marks.csv
marks_df = pd.read_csv("marks.csv")

# 1. Average marks of Maths
average_maths = marks_df["Maths"].mean()
print("Average marks of Maths:", average_maths)

# 2. Topper in Maths using .idxmax()
topper_idx = marks_df["Maths"].idxmax()
topper_record = marks_df.loc[topper_idx]

print("\nTopper in Maths:")
print("Name:", topper_record["Student"])
print("Maths Marks:", topper_record["Maths"])