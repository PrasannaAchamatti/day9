import pandas as pd
import numpy as np
data=pd.Series([1,2,3,4,5],index=["a","b","c","d","e"])
print(data)
print(data['a'])
marks = pd.Series([85, 90, 78], index=['Math', 'Physics', 'Chemistry'])

print(marks['Math'])
print(marks[['Math', 'Chemistry','Physics']])
print(data.size)
print(data.loc["a"])
print(marks.size)
print(data.shape)
print(marks.shape)
print(data.values)
print(marks.values)


scores = pd.Series([45, 67, 89, 34, 90])

passed = scores[scores > 60]
failed=scores[scores<60]
print(passed)
print(failed)



data1= pd.Series([10, None, 30, None])

print(data1.isnull())
print(data1.fillna(1))

print(data.iloc[3])
