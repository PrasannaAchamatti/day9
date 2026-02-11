import pandas as pd

dict={
    "name":["prasan","shub","virat","rohit"],
    "usn":[1,2,3,4],
    "age":[21,22,30,36],
    "branch":["cs","ai","cv","is"]
}
df=pd.DataFrame(dict)
print(df)

data=pd.read_csv("sample.csv")
print(data)
print(data.tail(3))
print(data.describe())
print(data.info())
print(data.shape)
print(data.sample())
print(data.head())
print(data.Name)
print(data[["Name","EmpID"]])

