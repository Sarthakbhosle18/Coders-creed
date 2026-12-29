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

print("\n4.Selecting Data")

print(df["Name"])
print(df[["Name", "Salary"]])

print("LOC:")
print(df.loc[0:3,["Name","Age"]])

print("ILOC")
print(df.iloc[0:4,0:3])

print ("\5.Adding and Updating columns")

df["Bonus"]=df["Salary"]*0.10
df.insert(1,"Country","India")
df["Total_Salary"]=df["Salary"]+df["Bonus"]
df["Salary"]=df["Salary"]+1000
print(df)

df.rename(columns={"Name:Employee_Name"},inplace=True)

print("\6.Filtering")

print("Salary>30000:")
print(df[df["Salary"]>30000])

print("Age>23:")
print(df[df["Age"]>23])

print("Mumbai Employees:")
print(df[df[city]=="Mumbai"])

print("Multiple Conditions:")
print(df[(df["Age"]>22)&(df["Salary"]>30000)])

print("OR Condition:")
print(df[(df["City"]=="Mumbai")| (df["City"]=="Pune")])

print("ISIN:")
print (df[df["City"].isin(["Mumbai","Delhi"])])

print("Between:")
print(df[df["Salary"].between(25000,40000)])

print("Query:")
print(df.query("Salary > 30000"))