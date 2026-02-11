import pandas as pd
data=pd.read_csv("test2.csv")
print(data.isnull())
print(data.fillna(1))

print(data.loc["0":"1","Name":"Department"])
print(data.loc[1:3,"Name":"Department"])
print(data.iloc[1:4,1:5])
data1 = data.rename(columns={'Name': 'Ename'})
print(data1)
r=(data.drop('Unnamed: 0', axis=1))
print(r)
passed = data[data['Age'] >25]
print(passed)
data["Age"]=data["Age"].fillna(value=data["Age"].mean())
print(data.Age.ffill())


