import numpy as np
import pandas as pd

data={
    "ID":[101,102,103,104,105,106,107,108],
    "Name":["Rahul","Amit","Priya","Neha","Rohit","Krishna","Sneha","Vijay"],
    "Age":[22,25,21,24,23,26,22,27],
    "Gender":["Male","Male","Female","Female","Male","Male","Female","Male"],
    "Department":["IT","HR","IT","Sales","HR","Sales","IT","HR"],
    "City":["Mumbai","Pune","Delhi","Mumbai","Nashik","Pune","Delhi","Mumbai"],
    "Salary":[25000,30000,35000,28000,40000,32000,45000,50000],
    "Joining_Date":[
        "2022-01-15","2023-02-20",
        "2022-03-10","2024-01-05",
        "2023-05-12","2024-06-15",
        "2022-08-25","2023-11-20"
    ]
}

df=pd.DataFrame(data)

df

print(df.drop_duplicates())

print("\nMathematic Function")


print("Sum:",df["Salary"].sum())
print("Mean:",df["Salary"].mean())
print("Median:",df["Salary"].median())
print("Maximum:",df["Salary"].max())
print("Minimum:",df["Salary"].min())
print("Standard Deviation:",df["Salary"].std())
print("Vaiance:",df["Salary"].var())
print("Count:",df["Salary"].count())

print("\nDuplicates")
print(df.duplicated())