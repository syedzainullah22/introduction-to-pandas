import pandas as pd 
print("Tak 1 :  Pandas sceries")
scores=[220,1490,90010, 4509, 6712]
player=pd.Series(scores,index=["zain","devil","warrior","Zack","Rambo"])
print(player)

print("Tak 2 :  Pandas DataFrame")
data = {
    "Scores": [220, 1490, 90010, 4509, 6712],
    "Players": ["zain", "devil", "warrior", "Zack", "Rambo"],
    "levels": ["beginner", "intermediate", "expert", "intermediate", "expert"],
    "wins": ["5", "10", "15", "20", "25"]
}
df = pd.DataFrame(data)
print(df)               

print("Task 3 :  Acessing the data from DataFrame")
print(df.loc[0])  # Accessing a single row
print(df.loc[2:3])  # Accessing multiple rows

print("Task 4 :  Peading the CSV File")
file=pd.read_csv("introduction to padas\scores - Sheet1.csv")
print(file.head())
print(file.tail(3))
print(file.info())
print("Task 5 : Cleaning the data")
print(file.isnull())
cleaned_data = file.dropna()  # Drop rows with missing values
print(cleaned_data)